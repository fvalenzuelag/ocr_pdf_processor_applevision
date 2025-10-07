#!/usr/bin/env python3
"""
Image Preprocessing Utilities for Enhanced OCR Accuracy
Improve OCR results by preprocessing images before processing
"""

import cv2
import numpy as np
from pathlib import Path
from typing import Optional, Tuple
import argparse


class ImagePreprocessor:
    """Image preprocessing utilities for better OCR accuracy"""
    
    def __init__(self):
        self.supported_formats = {'.png', '.jpg', '.jpeg', '.tiff', '.bmp'}
    
    def enhance_contrast(self, image_path: str, alpha: float = 1.5, beta: int = 0) -> str:
        """
        Enhance image contrast for better OCR accuracy
        
        Args:
            image_path: Path to input image
            alpha: Contrast control (1.0 = no change, >1.0 = more contrast)
            beta: Brightness control (0 = no change)
            
        Returns:
            Path to enhanced image
        """
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not load image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply contrast enhancement
        enhanced = cv2.convertScaleAbs(gray, alpha=alpha, beta=beta)
        
        # Save enhanced image
        output_path = self._get_output_path(image_path, "contrast_enhanced")
        cv2.imwrite(output_path, enhanced)
        
        return output_path
    
    def denoise_image(self, image_path: str, method: str = 'gaussian') -> str:
        """
        Remove noise from image
        
        Args:
            image_path: Path to input image
            method: Denoising method ('gaussian', 'bilateral', 'nlm')
            
        Returns:
            Path to denoised image
        """
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not load image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        if method == 'gaussian':
            denoised = cv2.GaussianBlur(gray, (5, 5), 0)
        elif method == 'bilateral':
            denoised = cv2.bilateralFilter(gray, 9, 75, 75)
        elif method == 'nlm':
            denoised = cv2.fastNlMeansDenoising(gray)
        else:
            raise ValueError(f"Unknown denoising method: {method}")
        
        # Save denoised image
        output_path = self._get_output_path(image_path, f"denoised_{method}")
        cv2.imwrite(output_path, denoised)
        
        return output_path
    
    def sharpen_image(self, image_path: str, strength: float = 1.0) -> str:
        """
        Sharpen image for better text clarity
        
        Args:
            image_path: Path to input image
            strength: Sharpening strength (0.0 = no sharpening, 1.0 = normal, >1.0 = more)
            
        Returns:
            Path to sharpened image
        """
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not load image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Create sharpening kernel
        kernel = np.array([[-1, -1, -1],
                          [-1,  9, -1],
                          [-1, -1, -1]]) * strength
        
        # Apply sharpening
        sharpened = cv2.filter2D(gray, -1, kernel)
        
        # Ensure values are in valid range
        sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)
        
        # Save sharpened image
        output_path = self._get_output_path(image_path, "sharpened")
        cv2.imwrite(output_path, sharpened)
        
        return output_path
    
    def correct_skew(self, image_path: str, max_angle: float = 45.0) -> str:
        """
        Correct skewed text in image
        
        Args:
            image_path: Path to input image
            max_angle: Maximum angle to correct (degrees)
            
        Returns:
            Path to deskewed image
        """
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not load image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150, apertureSize=3)
        
        # Find lines using Hough transform
        lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=100)
        
        if lines is not None:
            # Calculate angles
            angles = []
            for line in lines:
                rho, theta = line[0]
                angle = theta * 180 / np.pi
                if angle > 90:
                    angle -= 180
                angles.append(angle)
            
            # Get median angle
            median_angle = np.median(angles)
            
            # Only correct if angle is significant
            if abs(median_angle) > 0.5 and abs(median_angle) <= max_angle:
                # Rotate image
                h, w = gray.shape
                center = (w // 2, h // 2)
                rotation_matrix = cv2.getRotationMatrix2D(center, -median_angle, 1.0)
                corrected = cv2.warpAffine(gray, rotation_matrix, (w, h), 
                                         flags=cv2.INTER_CUBIC, 
                                         borderMode=cv2.BORDER_REPLICATE)
            else:
                corrected = gray
        else:
            corrected = gray
        
        # Save corrected image
        output_path = self._get_output_path(image_path, "deskewed")
        cv2.imwrite(output_path, corrected)
        
        return output_path
    
    def full_preprocessing(self, image_path: str, 
                          contrast_alpha: float = 1.5,
                          denoise_method: str = 'bilateral',
                          sharpen_strength: float = 1.0,
                          correct_skew: bool = True) -> str:
        """
        Apply full preprocessing pipeline
        
        Args:
            image_path: Path to input image
            contrast_alpha: Contrast enhancement factor
            denoise_method: Denoising method
            sharpen_strength: Sharpening strength
            correct_skew: Whether to correct skew
            
        Returns:
            Path to fully preprocessed image
        """
        print(f"Preprocessing image: {image_path}")
        
        # Step 1: Enhance contrast
        enhanced = self.enhance_contrast(image_path, alpha=contrast_alpha)
        print("  ✓ Enhanced contrast")
        
        # Step 2: Denoise
        denoised = self.denoise_image(enhanced, method=denoise_method)
        print("  ✓ Applied denoising")
        
        # Step 3: Sharpen
        sharpened = self.sharpen_image(denoised, strength=sharpen_strength)
        print("  ✓ Applied sharpening")
        
        # Step 4: Correct skew (optional)
        if correct_skew:
            final = self.correct_skew(sharpened)
            print("  ✓ Corrected skew")
        else:
            final = sharpened
        
        # Clean up intermediate files
        for temp_file in [enhanced, denoised, sharpened]:
            if temp_file != final:
                try:
                    Path(temp_file).unlink()
                except OSError:
                    pass
        
        print(f"  ✓ Preprocessing complete: {final}")
        return final
    
    def _get_output_path(self, input_path: str, suffix: str) -> str:
        """Generate output path with suffix"""
        input_path = Path(input_path)
        output_path = input_path.parent / f"{input_path.stem}_{suffix}{input_path.suffix}"
        return str(output_path)
    
    def is_supported_format(self, file_path: str) -> bool:
        """Check if file format is supported"""
        return Path(file_path).suffix.lower() in self.supported_formats


def main():
    """Main CLI interface for image preprocessing"""
    parser = argparse.ArgumentParser(description="Image Preprocessing for Enhanced OCR")
    parser.add_argument("image_path", help="Path to image file to preprocess")
    parser.add_argument("-o", "--output", help="Output file path (optional)")
    parser.add_argument("--contrast", type=float, default=1.5, 
                       help="Contrast enhancement factor (default: 1.5)")
    parser.add_argument("--denoise", choices=['gaussian', 'bilateral', 'nlm'], 
                       default='bilateral', help="Denoising method")
    parser.add_argument("--sharpen", type=float, default=1.0, 
                       help="Sharpening strength (default: 1.0)")
    parser.add_argument("--no-deskew", action="store_true", 
                       help="Skip skew correction")
    parser.add_argument("--full", action="store_true", 
                       help="Apply full preprocessing pipeline")
    
    args = parser.parse_args()
    
    if not Path(args.image_path).exists():
        print(f"Error: Image file not found: {args.image_path}")
        sys.exit(1)
    
    preprocessor = ImagePreprocessor()
    
    if not preprocessor.is_supported_format(args.image_path):
        print(f"Error: Unsupported image format. Supported: {preprocessor.supported_formats}")
        sys.exit(1)
    
    try:
        if args.full:
            # Apply full preprocessing pipeline
            output_path = preprocessor.full_preprocessing(
                args.image_path,
                contrast_alpha=args.contrast,
                denoise_method=args.denoise,
                sharpen_strength=args.sharpen,
                correct_skew=not args.no_deskew
            )
        else:
            # Apply individual preprocessing steps
            if args.contrast != 1.0:
                output_path = preprocessor.enhance_contrast(args.image_path, args.contrast)
            else:
                output_path = args.image_path
            
            if args.denoise != 'none':
                output_path = preprocessor.denoise_image(output_path, args.denoise)
            
            if args.sharpen != 0.0:
                output_path = preprocessor.sharpen_image(output_path, args.sharpen)
            
            if not args.no_deskew:
                output_path = preprocessor.correct_skew(output_path)
        
        print(f"\nPreprocessed image saved to: {output_path}")
        
    except Exception as e:
        print(f"Error during preprocessing: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
