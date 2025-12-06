"""Configuration loader for YAML config files."""
import yaml
from pathlib import Path
from typing import Dict, Any


def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """
    Load configuration from YAML file.
    
    Args:
        config_path: Path to the configuration file
        
    Returns:
        Dictionary containing configuration settings
        
    Raises:
        FileNotFoundError: If config file doesn't exist
        yaml.YAMLError: If config file is malformed
    """
    config_file = Path(config_path)
    
    if not config_file.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    
    with open(config_file, 'r') as f:
        config = yaml.safe_load(f)
    
    return config


def merge_cli_args(config: Dict[str, Any], args) -> Dict[str, Any]:
    """
    Merge command-line arguments into configuration.
    
    Args:
        config: Base configuration dictionary
        args: Parsed command-line arguments
        
    Returns:
        Updated configuration dictionary
    """
    if args.camera_index is not None:
        config['camera']['index'] = args.camera_index
    
    if args.width is not None:
        config['camera']['width'] = args.width
    
    if args.height is not None:
        config['camera']['height'] = args.height
    
    if args.debug:
        config['processing']['show_debug'] = True
    
    return config
