"""Model downloader utility for MediaPipe models."""
import urllib.request
import logging
from pathlib import Path


logger = logging.getLogger('invisible_cloak')


def download_model(url: str, target_path: str) -> bool:
    """
    Download model file from URL if it doesn't exist.
    
    Args:
        url: Download URL for the model
        target_path: Local path where model should be saved
        
    Returns:
        True if download successful or file already exists, False otherwise
    """
    model_file = Path(target_path)
    
    # Check if model already exists
    if model_file.exists():
        logger.info(f"Model already exists at {target_path}")
        return True
    
    # Create parent directory if it doesn't exist
    model_file.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        logger.info(f"Downloading model from {url}...")
        urllib.request.urlretrieve(url, target_path)
        logger.info(f"Model downloaded successfully to {target_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to download model: {e}")
        return False


def ensure_model_exists(config: dict) -> bool:
    """
    Ensure model file exists, download if necessary.
    
    Args:
        config: Configuration dictionary containing model settings
        
    Returns:
        True if model is available, False otherwise
    """
    model_config = config.get('model', {})
    model_path = model_config.get('path')
    download_if_missing = model_config.get('download_if_missing', True)
    download_url = model_config.get('download_url')
    
    if not model_path:
        logger.error("Model path not specified in configuration")
        return False
    
    # Check if model exists
    if Path(model_path).exists():
        return True
    
    # Download if configured to do so
    if download_if_missing and download_url:
        return download_model(download_url, model_path)
    else:
        logger.error(f"Model not found at {model_path} and auto-download is disabled")
        return False
