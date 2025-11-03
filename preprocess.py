import nibabel as nib
import numpy as np

def preprocess_image(image_path):
    image = nib.load(image_path)
    image_data = image.get_fdata()
    # Add preprocessing steps here
    return image_data
