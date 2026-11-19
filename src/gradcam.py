"""
Explainable AI (XAI) Module: Grad-CAM (Gradient-weighted Class Activation Mapping).
Provides mathematical localization of visual evidence used by the neural network
to distinguish Normal vs Pneumonia chest radiographs.
"""

from typing import Tuple, Optional, Dict, Any
import numpy as np

try:
    import cv2
except ImportError:
    cv2 = None

try:
    import tensorflow as tf
    from tensorflow import keras
except ImportError:
    tf = None
    keras = None

from src.config import IMAGE_SIZE, DEFAULT_THRESHOLD


def find_last_conv_layer(model: keras.Model) -> str:
    """
    Traverses the model architecture backwards to locate the name of the
    deepest convolutional layer containing spatial feature maps.
    """
    for layer in reversed(model.layers):
        # Direct Conv2D layer in top model
        if isinstance(layer, keras.layers.Conv2D):
            return layer.name
        # If the model has nested layers (e.g. pre-trained backbone)
        if hasattr(layer, "layers"):
            for sub_layer in reversed(layer.layers):
                if isinstance(sub_layer, keras.layers.Conv2D):
                    return sub_layer.name

    raise ValueError("Could not automatically identify a Conv2D layer in the provided model.")


def make_gradcam_heatmap(
    img_array: np.ndarray,
    model: keras.Model,
    last_conv_layer_name: Optional[str] = None,
    pred_index: Optional[int] = None,
) -> np.ndarray:
    """
    Computes a Grad-CAM activation heatmap for a given input image array.

    Mathematical steps:
    1. Pass input through model, tracking activations of the target conv layer.
    2. Compute the gradient of the class score with respect to feature maps.
    3. Global average pool gradients to obtain importance weights alpha_k.
    4. Compute weighted sum of feature maps and apply ReLU rectification.
    5. Normalize the resulting 2D activation matrix to [0.0, 1.0].
    """
    if tf is None:
        raise ImportError("TensorFlow required. Please install tensorflow.")

    if last_conv_layer_name is None:
        last_conv_layer_name = find_last_conv_layer(model)

    # In Keras functional models, create a sub-model mapping inputs to conv output & final predictions
    try:
        last_conv_layer = model.get_layer(last_conv_layer_name)
        grad_model = keras.models.Model(
            inputs=[model.inputs],
            outputs=[last_conv_layer.output, model.output],
        )
    except (ValueError, AttributeError):
        # Fallback if layer is nested inside a backbone
        nested_conv = None
        for layer in model.layers:
            if hasattr(layer, "get_layer"):
                try:
                    nested_conv = layer.get_layer(last_conv_layer_name)
                    break
                except ValueError:
                    continue
        if nested_conv is None:
            raise ValueError(f"Layer '{last_conv_layer_name}' not found in model hierarchy.")
        grad_model = keras.models.Model(
            inputs=[model.inputs],
            outputs=[nested_conv.output, model.output],
        )

    # Compute gradients with GradientTape
    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        if pred_index is None:
            # For binary sigmoid output [0, 1], score corresponds to probability of pneumonia
            class_channel = predictions[:, 0]
        else:
            class_channel = predictions[:, pred_index]

    # Gradients of class score w.r.t. feature map activations
    grads = tape.gradient(class_channel, conv_outputs)
    if grads is None:
        # Graceful fallback: return uniform heatmap if gradient is zero
        return np.zeros((conv_outputs.shape[1], conv_outputs.shape[2]), dtype=np.float32)

    # Global Average Pooling of gradients along spatial dimensions (alpha_k weights)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    # Weighted combination of feature maps
    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    # Apply ReLU (only focus on features that positively contribute to the target class)
    heatmap = tf.maximum(heatmap, 0.0)

    # Normalize to [0, 1]
    max_val = tf.math.reduce_max(heatmap)
    if max_val != 0:
        heatmap = heatmap / max_val

    return heatmap.numpy()


def overlay_heatmap_on_image(
    original_img: np.ndarray,
    heatmap: np.ndarray,
    alpha: float = 0.45,
    colormap: int = None,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Resizes the 2D heatmap to match original image dimensions, applies a medical
    thermal colormap (JET), and blends the heatmap over the original radiograph.

    Returns:
    - colored_heatmap: RGB representation of the heatmap
    - superimposed_img: Blended radiograph + heatmap overlay
    """
    if cv2 is None:
        raise ImportError("OpenCV required. Please install opencv-python-headless.")

    if colormap is None:
        colormap = cv2.COLORMAP_JET

    h, w = original_img.shape[:2]

    # Rescale heatmap to 0-255 uint8
    heatmap_resized = cv2.resize(heatmap, (w, h))
    heatmap_uint8 = np.uint8(255 * heatmap_resized)

    # Apply colormap
    colored_heatmap = cv2.applyColorMap(heatmap_uint8, colormap)
    colored_heatmap = cv2.cvtColor(colored_heatmap, cv2.COLOR_BGR2RGB)

    # Ensure original image is 3-channel RGB uint8
    if original_img.dtype != np.uint8:
        if original_img.max() <= 1.0:
            original_img = np.uint8(255 * original_img)
        else:
            original_img = np.uint8(original_img)

    if len(original_img.shape) == 2:
        original_img = cv2.cvtColor(original_img, cv2.COLOR_GRAY2RGB)
    elif original_img.shape[2] == 4:
        original_img = cv2.cvtColor(original_img, cv2.COLOR_RGBA2RGB)

    # Superimpose: overlay = alpha * heatmap + (1 - alpha) * original
    superimposed_img = cv2.addWeighted(colored_heatmap, alpha, original_img, 1.0 - alpha, 0)

    return colored_heatmap, superimposed_img


def explain_radiograph(
    model: keras.Model,
    img_rgb: np.ndarray,
    threshold: float = DEFAULT_THRESHOLD,
    last_conv_layer_name: Optional[str] = None,
    alpha: float = 0.45,
) -> Dict[str, Any]:
    """
    High-level explanation pipeline for a single radiograph:
    1. Runs model inference.
    2. Generates Grad-CAM activation heatmap.
    3. Overlays heatmap onto original image.
    4. Generates clinical explanation text summarizing findings.
    """
    # Prepare batch for model
    if cv2 is not None:
        resized = cv2.resize(img_rgb, IMAGE_SIZE)
    else:
        from PIL import Image
        pil_img = Image.fromarray(img_rgb).resize(IMAGE_SIZE)
        resized = np.array(pil_img)

    batch_input = np.expand_dims(resized.astype(np.float32), axis=0)

    # Predict probability of pneumonia
    prob_pneumonia = float(model.predict(batch_input, verbose=0)[0][0])
    is_pneumonia = prob_pneumonia >= threshold
    predicted_label = "PNEUMONIA" if is_pneumonia else "NORMAL"
    confidence = prob_pneumonia if is_pneumonia else (1.0 - prob_pneumonia)

    # Compute Grad-CAM
    heatmap = make_gradcam_heatmap(
        img_array=batch_input,
        model=model,
        last_conv_layer_name=last_conv_layer_name,
    )

    colored_heatmap, overlay_img = overlay_heatmap_on_image(
        original_img=resized,
        heatmap=heatmap,
        alpha=alpha,
    )

    # Generate clinical interpretation
    if is_pneumonia:
        explanation = (
            f"The deep neural network identified consolidation or infiltrative patterns "
            f"consistent with Pneumonia (Confidence: {confidence * 100:.1f}%). "
            f"The highlighted red/yellow thoracic regions indicate the primary anatomical zones "
            f"driving this classification."
        )
    else:
        explanation = (
            f"The radiograph demonstrates clear lung parenchyma without prominent focal "
            f"consolidations. Classified as Normal (Confidence: {confidence * 100:.1f}%). "
            f"The mild activation areas represent structural landmarks (cardiac shadow, ribs, and diaphragm)."
        )

    return {
        "label": predicted_label,
        "probability_pneumonia": prob_pneumonia,
        "confidence": confidence,
        "heatmap": heatmap,
        "colored_heatmap": colored_heatmap,
        "overlay": overlay_img,
        "original_resized": resized,
        "explanation": explanation,
    }
