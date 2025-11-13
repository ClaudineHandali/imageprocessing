"""
Script to generate example outputs for the showcase
Run this after setting up your demo folder structure
"""

from project import *
import os
import glob

# Create output directories if they don't exist
os.makedirs('demo/assets/original', exist_ok=True)
os.makedirs('demo/assets/processed', exist_ok=True)
os.makedirs('demo/assets/audio', exist_ok=True)

print("Starting example generation...")
print("\n🔍 Searching for available images...")

# ============================================================================
# FIND AVAILABLE IMAGE FILES
# ============================================================================

# Look for images in common locations
possible_image_paths = [
    'img/test_image_32x32.png',
    'img/test_image.png',
    'img/square_32x32.png',
    'test_image_32x32.png',
    'test_image.png',
]

# Also search for any PNG files in the directory
png_files = glob.glob('**/*.png', recursive=True)
png_files = [f for f in png_files if 'demo/' not in f and 'out/' not in f and 'exp/' not in f]

# Combine lists
all_possible_images = possible_image_paths + png_files

# Try to find a valid image
test_image_path = None
for img_path in all_possible_images:
    if os.path.exists(img_path):
        test_image_path = img_path
        print(f"✅ Found image: {img_path}")
        break

if test_image_path is None:
    print("\n❌ ERROR: No test images found!")
    print("\nPlease do one of the following:")
    print("1. Make sure you have an 'img/' folder with test images")
    print("2. Download a sample image and save it as 'test_image.png'")
    print("3. Create a simple test image:")
    print("\n   from PIL import Image")
    print("   import numpy as np")
    print("   img = Image.fromarray(np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8))")
    print("   img.save('test_image.png')")
    print("\nAvailable files in current directory:")
    print(os.listdir('.'))
    exit(1)

# ============================================================================
# IMAGE PROCESSING EXAMPLES
# ============================================================================

print("\n📸 Generating image processing examples...")

try:
    # Load the test image
    img = img_read_helper(test_image_path)
    print(f"  Image size: {img.size()}")
    
    # Create processor
    proc = PremiumImageProcessing()
    
    # Save original
    print("  → Saving original image...")
    img_save_helper('demo/assets/original/test_image.png', img)
    
    # Generate transformations
    print("  → Generating grayscale...")
    img_gray = proc.grayscale(img)
    img_save_helper('demo/assets/processed/grayscale.png', img_gray)
    
    print("  → Generating negate...")
    img_negate = proc.negate(img)
    img_save_helper('demo/assets/processed/negate.png', img_negate)
    
    print("  → Generating rotation...")
    img_rotate = proc.rotate_180(img)
    img_save_helper('demo/assets/processed/rotate_180.png', img_rotate)
    
    print("  → Generating brightness adjustment...")
    img_bright = proc.adjust_brightness(img, 1.5)
    img_save_helper('demo/assets/processed/brightness.png', img_bright)
    
    print("  → Generating edge detection...")
    img_edge = proc.edge_highlight(img)
    img_save_helper('demo/assets/processed/edge_detection.png', img_edge)
    
    print("  → Generating pixelation (4x4)...")
    img_pixel4 = proc.pixelate(img, 4)
    img_save_helper('demo/assets/processed/pixelate_4x4.png', img_pixel4)
    
    print("  → Generating pixelation (8x8)...")
    img_pixel8 = proc.pixelate(img, 8)
    img_save_helper('demo/assets/processed/pixelate_8x8.png', img_pixel8)
    
    print("\n✅ Image processing examples generated successfully!")
    
except Exception as e:
    print(f"\n❌ Error processing image: {e}")
    import traceback
    traceback.print_exc()

# ============================================================================
# AUDIO PROCESSING EXAMPLES
# ============================================================================

print("\n🎵 Searching for audio files...")

# Look for audio files
possible_audio_paths = [
    'audio/one_summers_day.wav',
    'audio/test_audio.wav',
    'one_summers_day.wav',
]

# Search for any WAV files
wav_files = glob.glob('**/*.wav', recursive=True)
wav_files = [f for f in wav_files if 'demo/' not in f and 'out/' not in f and 'exp/' not in f]

all_possible_audio = possible_audio_paths + wav_files

audio_path = None
for aud_path in all_possible_audio:
    if os.path.exists(aud_path):
        audio_path = aud_path
        print(f"✅ Found audio: {aud_path}")
        break

if audio_path:
    try:
        # Load the audio
        audio = audio_read_helper(audio_path)
        print(f"  Audio samples: {len(audio.wave)}")
        
        # Create processor
        multi_proc = PremiumPlusMultimediaProcessing()
        
        # Generate transformations
        print("  → Generating reversed audio...")
        audio_reversed = multi_proc.reverse_song(audio)
        audio_save_helper('demo/assets/audio/reversed.wav', audio_reversed)
        
        print("  → Generating slowed down audio (2x)...")
        audio_slow = multi_proc.slow_down(audio, 2)
        audio_save_helper('demo/assets/audio/slowed_2x.wav', audio_slow)
        
        print("  → Generating sped up audio (2x)...")
        audio_fast = multi_proc.speed_up(audio, 2)
        audio_save_helper('demo/assets/audio/sped_up_2x.wav', audio_fast)
        
        print("  → Generating reverb effect...")
        audio_reverb = multi_proc.reverb(audio)
        audio_save_helper('demo/assets/audio/reverb.wav', audio_reverb)
        
        print("  → Generating clipped audio (30-70%)...")
        audio_clip = multi_proc.clip_song(audio, 30, 70)
        audio_save_helper('demo/assets/audio/clipped_30_70.wav', audio_clip)
        
        print("\n✅ Audio processing examples generated successfully!")
        
    except Exception as e:
        print(f"\n❌ Error processing audio: {e}")
        import traceback
        traceback.print_exc()
else:
    print("  ⚠️  No audio files found")
    print("  Skipping audio examples...")
    print("  (Audio processing will still work, just won't have examples)")

# ============================================================================
# KNN CLASSIFIER EXAMPLE
# ============================================================================

print("\n🤖 Testing KNN classifier...")

if os.path.exists('knn_data') and test_image_path:
    try:
        result = knn_tests(test_image_path)
        print(f"  ✅ Classification result: {result}")
    except Exception as e:
        print(f"  ⚠️  KNN test failed: {e}")
else:
    if not os.path.exists('knn_data'):
        print("  ⚠️  knn_data folder not found")
    print("  Skipping KNN example...")

print("\n" + "="*60)
print("✅ GENERATION COMPLETE!")
print("="*60)
print("\nGenerated files:")
if os.path.exists('demo/assets/original/test_image.png'):
    print("  📁 demo/assets/original/test_image.png")
if os.path.exists('demo/assets/processed'):
    processed_files = os.listdir('demo/assets/processed')
    for f in processed_files:
        print(f"  📁 demo/assets/processed/{f}")
if os.path.exists('demo/assets/audio') and os.listdir('demo/assets/audio'):
    audio_files = os.listdir('demo/assets/audio')
    for f in audio_files:
        print(f"  📁 demo/assets/audio/{f}")

print("\n💡 Next steps:")
print("1. Copy the HTML showcase to demo/index.html")
print("2. Open demo/index.html in your browser to view")
print("3. Or run: cd demo && python -m http.server 8000")
print("4. Commit to GitHub and enable GitHub Pages")