"""Background capture module for invisible cloak effect."""
import cv2
import numpy as np
import logging


logger = logging.getLogger('invisible_cloak')


def capture_background(cap: cv2.VideoCapture, num_frames: int = 60) -> np.ndarray:
    """
    Capture background by reading multiple frames before person enters.
    
    Args:
        cap: OpenCV VideoCapture object
        num_frames: Number of frames to capture for stable background
        
    Returns:
        Background frame as numpy array
        
    Raises:
        RuntimeError: If unable to capture background frames
    """
    logger.info(f"Capturing background... Please move out of frame.")
    logger.info(f"Reading {num_frames} frames for stable background...")
    
    background = None
    
    for i in range(num_frames):
        ret, frame = cap.read()
        
        if not ret:
            raise RuntimeError(f"Failed to capture background frame {i+1}/{num_frames}")
        
        # Use the last frame as background
        background = frame.copy()
        
        # Show progress every 10 frames
        if (i + 1) % 10 == 0:
            logger.info(f"Captured {i+1}/{num_frames} frames...")
    
    logger.info("Background captured successfully!")
    return background
