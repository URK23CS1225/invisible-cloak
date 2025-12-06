"""MediaPipe Selfie Segmentation wrapper."""
import cv2
import numpy as np
import mediapipe as mp
import logging


logger = logging.getLogger('invisible_cloak')


class SelfieSegmentor:
    """Wrapper for MediaPipe Selfie Segmentation model."""
    
    def __init__(self, model_path: str):
        """
        Initialize the selfie segmentor.
        
        Args:
            model_path: Path to the TFLite model file
        """
        self.model_path = model_path
        logger.info(f"Initializing MediaPipe Selfie Segmentation with model: {model_path}")
        
        # Initialize MediaPipe Selfie Segmentation
        self.mp_selfie_segmentation = mp.solutions.selfie_segmentation
        self.segmentor = self.mp_selfie_segmentation.SelfieSegmentation(
            model_selection=0  # 0 for general model (~4.8 MB)
        )
        
        logger.info("Segmentor initialized successfully")
    
    def get_mask(self, frame: np.ndarray) -> np.ndarray:
        """
        Generate segmentation mask for the given frame.
        
        Args:
            frame: Input BGR frame from camera
            
        Returns:
            Binary mask where 1 = person, 0 = background
        """
        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame
        results = self.segmentor.process(rgb_frame)
        
        # Get segmentation mask (values between 0 and 1)
        mask = results.segmentation_mask
        
        # Convert to binary mask (threshold at 0.5)
        binary_mask = (mask > 0.5).astype(np.uint8)
        
        return binary_mask
    
    def close(self):
        """Release resources."""
        if self.segmentor:
            self.segmentor.close()
            logger.info("Segmentor closed")
