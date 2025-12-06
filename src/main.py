"""Main entry point for the AI-Based Invisible Cloak application."""
import argparse
import cv2
import sys
import time
import logging
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.config_loader import load_config, merge_cli_args
from src.utils.logger import setup_logger
from src.utils.model_downloader import ensure_model_exists
from src.background import capture_background
from src.segmentor import SelfieSegmentor
from src.invisibility_engine import apply_invisibility_effect, add_fps_overlay


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='AI-Based Invisible Cloak using MediaPipe Selfie Segmentation'
    )
    parser.add_argument('--debug', action='store_true',
                        help='Enable debug mode and show extra windows')
    parser.add_argument('--camera-index', type=int, default=None,
                        help='Override camera index from config')
    parser.add_argument('--width', type=int, default=None,
                        help='Override frame width')
    parser.add_argument('--height', type=int, default=None,
                        help='Override frame height')
    return parser.parse_args()


def initialize_camera(config: dict) -> cv2.VideoCapture:
    """
    Initialize camera with error handling.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        OpenCV VideoCapture object
        
    Raises:
        RuntimeError: If camera cannot be opened
    """
    camera_config = config['camera']
    camera_index = camera_config['index']
    width = camera_config['width']
    height = camera_config['height']
    
    logger = logging.getLogger('invisible_cloak')
    logger.info(f"Opening camera {camera_index} with resolution {width}x{height}")
    
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        raise RuntimeError(
            f"Failed to open camera {camera_index}. "
            "Please check:\n"
            "1. Camera is connected and not in use by another application\n"
            "2. You have permission to access the camera\n"
            "3. On Ubuntu, ensure you're in the 'video' group: sudo usermod -a -G video $USER"
        )
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    
    logger.info("Camera initialized successfully")
    return cap


def main():
    """Main application loop."""
    # Parse arguments
    args = parse_arguments()
    
    # Load configuration
    try:
        config = load_config('config.yaml')
        config = merge_cli_args(config, args)
    except Exception as e:
        print(f"Error loading configuration: {e}")
        sys.exit(1)
    
    # Setup logger
    logger = setup_logger(config)
    logger.info("Starting AI-Based Invisible Cloak application")
    
    # Ensure model exists
    if not ensure_model_exists(config):
        logger.error("Model file not available. Exiting.")
        sys.exit(1)
    
    cap = None
    segmentor = None
    
    try:
        # Initialize camera
        cap = initialize_camera(config)
        
        # Capture background
        background = capture_background(
            cap, 
            config['processing']['background_capture_frames']
        )
        
        # Initialize segmentor
        model_path = config['model']['path']
        segmentor = SelfieSegmentor(model_path)
        
        # Display settings
        window_name = config['display']['window_name']
        show_fps = config['display']['show_fps']
        show_debug = config['processing']['show_debug']
        
        logger.info("Starting main loop. Press 'q' to quit.")
        
        # FPS calculation
        fps = 0
        frame_count = 0
        start_time = time.time()
        
        while True:
            ret, frame = cap.read()
            
            if not ret:
                logger.warning("Failed to read frame from camera")
                break
            
            # Get segmentation mask
            mask = segmentor.get_mask(frame)
            
            # Apply invisibility effect
            result = apply_invisibility_effect(frame, background, mask)
            
            # Add FPS overlay if enabled
            if show_fps:
                result = add_fps_overlay(result, fps)
            
            # Display result
            cv2.imshow(window_name, result)
            
            # Debug windows
            if show_debug:
                cv2.imshow('Debug: Mask', mask * 255)
                cv2.imshow('Debug: Original Frame', frame)
            
            # Calculate FPS
            frame_count += 1
            if frame_count % 30 == 0:
                end_time = time.time()
                fps = 30 / (end_time - start_time)
                start_time = time.time()
            
            # Check for quit key
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                logger.info("Quit key pressed")
                break
        
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
    except Exception as e:
        logger.error(f"Error during execution: {e}", exc_info=True)
        sys.exit(1)
    finally:
        # Cleanup
        logger.info("Cleaning up resources...")
        if cap is not None:
            cap.release()
        if segmentor is not None:
            segmentor.close()
        cv2.destroyAllWindows()
        logger.info("Application closed successfully")


if __name__ == '__main__':
    main()
