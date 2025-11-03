import os
import numpy as np
from torch.utils.data import Dataset

class BrainTumorDataset(Dataset):
    def __init__(self, images_dir):
        self.images_dir = images_dir
        self.image_files = os.listdir(images_dir)
    def __len__(self):
        return len(self.image_files)
    def __getitem__(self, idx):
        image_path = os.path.join(self.images_dir, self.image_files[idx])
        image = preprocess_image(image_path)
        return image
