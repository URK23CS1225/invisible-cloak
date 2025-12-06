"""Core invisibility effect engine."""
import cv2
import numpy as np


def apply_invisibility_effect(frame: np.ndarray, background: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """
    Apply invisibility effect by replacing person region with background.
    
    Args:
        frame: Current camera frame
        background: Pre-captured background frame
        mask: Binary segmentation mask (1 = person, 0 = background)
        
    Returns:
        Frame with invisibility effect applied
    """
    # Ensure mask has 3 channels to match frame dimensions
    mask_3ch = np.stack([mask] * 3, axis=-1)
    
    # Invert mask: 1 where background should show, 0 where person is
    inverted_mask = 1 - mask_3ch
    
    # Keep background where person is detected (inverted mask)
    invisible_region = background * inverted_mask
    
    # Keep original frame where person is not detected
    visible_region = frame * mask_3ch
    
    # Combine both regions
    result = invisible_region + visible_region
    
    return result.astype(np.uint8)


def add_fps_overlay(frame: np.ndarray, fps: float) -> np.ndarray:
    """
    Add FPS counter overlay to frame.
    
    Args:
        frame: Input frame
        fps: Current FPS value
        
    Returns:
        Frame with FPS overlay
    """
    text = f"FPS: {fps:.1f}"
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                1, (0, 255, 0), 2, cv2.LINE_AA)
    return frame
