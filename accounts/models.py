import os
from django.db import models
from django.contrib.auth.models import User
from PIL import Image

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(default='default.jpg', upload_to='profile_pics')
    bio = models.TextField(max_length=500, blank=True)
    current_cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.user.username}'s Profile Workspace"

    def save(self, *args, **kwargs):
        # 1. First save the model record to generate the file path reference properly
        super().save(*args, **kwargs)
        
        # 2. DEFENSIVE CHECK: Only process the image if it physically exists on disk
        if self.avatar and os.path.exists(self.avatar.path):
            # Optimization: Skip resizing if it's the un-uploaded default placeholder file
            if os.path.basename(self.avatar.path) == 'default.jpg':
                return
                
            img = Image.open(self.avatar.path)
            if img.height > 300 or img.width > 300:
                output_size = (300, 300)
                img.thumbnail(output_size)
                img.save(self.avatar.path)