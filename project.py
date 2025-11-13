"""
DSC 20 Project
Name(s): Claudine Maura Handali, Calvin Magsie
PID(s):  A18570527
Sources: None
"""

import numpy as np
import os
from PIL import Image
import wave
import struct
# import matplotlib.pyplot as plt

NUM_CHANNELS = 3


# --------------------------------------------------------------------------- #

# YOU SHOULD NOT MODIFY THESE TWO METHODS

def img_read_helper(path):
    """
    Creates an RGBImage object from the given image file
    """
    # Open the image in RGB
    img = Image.open(path).convert("RGB")
    # Convert to numpy array and then to a list
    matrix = np.array(img).tolist()
    # Use student's code to create an RGBImage object
    return RGBImage(matrix)


def img_save_helper(path, image):
    """
    Saves the given RGBImage instance to the given path
    """
    # Convert list to numpy array
    img_array = np.array(image.get_pixels())
    # Convert numpy array to PIL Image object
    img = Image.fromarray(img_array.astype(np.uint8))
    # Save the image object to path
    img.save(path)


# --------------------------------------------------------------------------- #

# Part 1: RGB Image #
class RGBImage:
    """
    Represents an image in RGB format
    """

    def __init__(self, pixels):
        """
        Initializes a new RGBImage object

        # Test with non-rectangular list
        >>> pixels = [
        ...              [[255, 255, 255], [255, 255, 255]],
        ...              [[255, 255, 255]]
        ...          ]
        >>> RGBImage(pixels)
        Traceback (most recent call last):
        ...
        TypeError

        # Test instance variables
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.pixels
        [[[255, 255, 255], [0, 0, 0]]]
        >>> img.num_rows
        1
        >>> img.num_cols
        2
        """
        # YOUR CODE GOES HERE #

        # Raise exceptions here
        try:
            
            if not isinstance(pixels, list) or len(pixels) == 0:
                raise TypeError
            
            self.num_rows = len(pixels)
            self.num_cols = len(pixels[0])

            if not all(len(row) == self.num_cols for row in pixels):
                raise TypeError

            rgb_channels = 3
            max_intensity = 255
            for row in pixels:
                for pixel in row:
                    if not isinstance(pixel, list) or len(pixel) !=\
                     rgb_channels:
                        raise TypeError()
                    if not all(isinstance(val, int) and 0 <= val <=\
                     max_intensity for val in pixel):
                        raise ValueError

            self.pixels = pixels
            self.num_rows = len(pixels)
            self.num_cols = len(pixels[0])
            return 
        except TypeError as e:
            raise e  
        except ValueError as e:
            raise e  

    def size(self):
        """
        Returns the size of the image in (rows, cols) format

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.size()
        (1, 2)
        """
        return (self.num_rows, self.num_cols)

    def get_pixels(self):
        """
        Returns a copy of the image pixel array

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_pixels = img.get_pixels()

        # Check if this is a deep copy
        >>> img_pixels                               # Check the values
        [[[255, 255, 255], [0, 0, 0]]]
        >>> id(pixels) != id(img_pixels)             # Check outer list
        True
        >>> id(pixels[0]) != id(img_pixels[0])       # Check row
        True
        >>> id(pixels[0][0]) != id(img_pixels[0][0]) # Check pixel
        True
        """
        return [[pixel[:] for pixel in row] for row in self.pixels]

    def copy(self):
        """
        Returns a copy of the RGBImage instance, with a deep copy of the pixels.

        This creates a new RGBImage instance with the same pixel data.
        """
        # Create a new RGBImage instance using the deep copy of pixels
        return RGBImage(self.get_pixels())

    def get_pixel(self, row, col):
        """
        Returns the (R, G, B) value at the given position

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)

        # Test with an invalid index
        >>> img.get_pixel(1, 0)
        Traceback (most recent call last):
        ...
        ValueError

        # Run and check the returned value
        >>> img.get_pixel(0, 0)
        (255, 255, 255)
        """
        if not isinstance(row, int) or not isinstance(col, int):
            raise TypeError
        
       
        if row < 0 or col < 0 or row >= self.num_rows or col >= self.num_cols:
            raise ValueError
        
        return tuple(self.pixels[row][col])
    
    def set_pixel(self, row, col, new_color):
        """
        Sets the (R, G, B) value at the given position

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)

        # Test with an invalid new_color tuple
        >>> img.set_pixel(0, 0, (256, 0, 0))
        Traceback (most recent call last):
        ...
        ValueError

        # Check that the R/G/B value with negative is unchanged
        >>> img.set_pixel(0, 0, (-1, 0, 0))
        >>> img.pixels
        [[[255, 0, 0], [0, 0, 0]]]
        """
        max_intensity = 255
        length = 3
        if not isinstance(row, int) or not isinstance(col, int):
            raise TypeError
        
        if row < 0 or col < 0 or row >= self.num_rows or col >= self.num_cols:
            raise ValueError
        
        if not isinstance(new_color, tuple) or len(new_color) != length\
         or not all(isinstance(x, int) for x in new_color):
            raise TypeError
        
        if any(val > max_intensity for val in new_color):
            raise ValueError
        
        pixel = self.pixels[row][col]
        r, g, b = new_color
        
        if r >= 0:
            pixel[0] = r
        if g >= 0:
            pixel[1] = g
        if b >= 0:
            pixel[2] = b




# Part 2: Image Processing Template Methods #
class ImageProcessingTemplate:
    """
    Contains assorted image processing methods
    Intended to be used as a parent class
    """

    def __init__(self):
        """
        Creates a new ImageProcessingTemplate object

        # Check that the cost was assigned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost
        0
        """
        # YOUR CODE GOES HERE #
        self.cost = 0

    def get_cost(self):
        """
        Returns the current total incurred cost

        # Check that the cost value is returned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost = 50 # Manually modify cost
        >>> img_proc.get_cost()
        50
        """
        return self.cost

    def negate(self, image):
        """
        Returns a negated copy of the given image

        # Check if this is returning a new RGBImage instance
        >>> img_proc = ImageProcessingTemplate()
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_negate = img_proc.negate(img)
        >>> id(img) != id(img_negate) # Check for new RGBImage instance
        True

        # The following is a description of how this test works
        # 1 Create a processor
        # 2/3 Read in the input and expected output
        # 4 Modify the input
        # 5 Compare the modified and expected
        # 6 Write the output to file
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()                            # 1
        >>> img = img_read_helper('img/test_image_32x32.png')                 # 2
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_negate.png')  # 3
        >>> img_negate = img_proc.negate(img)                               # 4
        >>> img_negate.pixels == img_exp.pixels # Check negate output       # 5
        True
        >>> img_save_helper('img/out/test_image_32x32_negate.png', img_negate)# 6
        """
        max_intensity = 255
        r_channel = 0
        g_channel = 1
        b_channel = 2
        negated_pixels = [
            [[max_intensity - pixel[r_channel], max_intensity - \
            pixel[g_channel], max_intensity - pixel[b_channel]] for pixel in row]
            for row in image.get_pixels()
        ]
        return RGBImage(negated_pixels)

    def grayscale(self, image):
        """
        Returns a grayscale copy of the given image

        # See negate for info on this test
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_gray.png')
        >>> img_gray = img_proc.grayscale(img)
        >>> img_gray.pixels == img_exp.pixels # Check grayscale output
        True
        >>> img_save_helper('img/out/test_image_32x32_gray.png', img_gray)
        """
        rgb_channels = 3
        grayscale_pixels = [
            [
                [(sum(pixel) // rgb_channels)] * rgb_channels 
                for pixel in row
            ]
            for row in image.get_pixels()
        ]
        return RGBImage(grayscale_pixels)

    def rotate_180(self, image):
        """
        Returns a rotated version of the given image

        # See negate for info on this test
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_rotate.png')
        >>> img_rotate = img_proc.rotate_180(img)
        >>> img_rotate.pixels == img_exp.pixels # Check rotate_180 output
        True
        >>> img_save_helper('img/out/test_image_32x32_rotate.png', img_rotate)
        """
        rotated_pixels = [
            row[::-1] for row in image.get_pixels()[::-1]
        ]
        return RGBImage(rotated_pixels)

    def get_average_brightness(self, image):
        """
        Returns the average brightness for the given image

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_proc.get_average_brightness(img)
        86
        """
        total_brightness = sum(
            (sum(pixel) // 3) for row in image.get_pixels() for pixel in row
        )
        total_pixels = sum(len(row) for row in image.get_pixels())
        return total_brightness // total_pixels

    def adjust_brightness(self, image, intensity):
        """
        Returns a new image with adjusted brightness level

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_adjusted.png')
        >>> img_adjust = img_proc.adjust_brightness(img, 1.2)
        >>> img_adjust.pixels == img_exp.pixels # Check adjust_brightness
        True
        >>> img_save_helper('img/out/test_image_32x32_adjusted.png', img_adjust)
        """
        if not isinstance(intensity, float):
            raise TypeError
        max

        def clamp(value):
            """Clamps the pixel value between 0 and 255."""
            return max(0, min(255, value))

        adjusted_pixels = [
            [
                [clamp(int(pixel[i] * intensity)) for i in range(3)]
                for pixel in row
            ]
            for row in image.get_pixels()
        ]
        
        return RGBImage(adjusted_pixels)

    # Part 3: Standard Image Processing Methods #
class StandardImageProcessing(ImageProcessingTemplate):
    """
    Represents a standard tier of an image processor
    """

    def __init__(self):
        """
        Creates a new StandardImageProcessing object

        # Check that the cost was assigned
        >>> img_proc = StandardImageProcessing()
        >>> img_proc.cost
        0
        """
        # YOUR CODE GOES HERE #
        self.cost = 0
        self.free_calls = 0
        super().__init__()

    def negate(self, image):
        """
        Returns a negated copy of the given image

        # Check the expected cost
        >>> img_proc = StandardImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> negated = img_proc.negate(img_in)
        >>> img_proc.get_cost()
        5

        # Check that negate works the same as in the parent class
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_negate.png')
        >>> img_negate = img_proc.negate(img)
        >>> img_negate.pixels == img_exp.pixels # Check negate output
        True
        """
        negate_cost = 5
        if self.free_calls > 0:
            self.free_calls -= 1  # Reduce the number of free calls left
        else:
            self.cost += negate_cost  # Add cost if no free calls left
        
        # Call the parent's negate method
        return super().negate(image)
 

    def grayscale(self, image):
        """
        Returns a grayscale copy of the given image

        """
        grayscale_cost = 6
        if self.free_calls > 0:
            self.free_calls -= 1  # Reduce the number of free calls left
        else:
            self.cost += grayscale_cost  # Add cost if no free calls left
        
        # Call the parent's grayscale method
        return super().grayscale(image)

    def rotate_180(self, image):
        """
        Returns a rotated version of the given image
        """
        rotate_cost = 10
        if self.free_calls > 0:
            self.free_calls -= 1  
        else:
            self.cost += rotate_cost  
        
        
        return super().rotate_180(image)


    def adjust_brightness(self, image, intensity):
        """
        Returns a new image with adjusted brightness level
        """
        adjust_brightness_cost = 1
        if self.free_calls > 0:
            self.free_calls -= 1 
        else:
            self.cost += adjust_brightness_cost 
        
       
        return super().adjust_brightness(image, intensity)

    def redeem_coupon(self, amount):
        """
        Makes the given number of methods calls free

        # Check that the cost does not change for a call to negate
        # when a coupon is redeemed
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_proc.redeem_coupon(1)
        >>> img = img_proc.rotate_180(img)
        >>> img_proc.get_cost()
        0
        """
        if not isinstance(amount, int):
            raise TypeError("Amount must be an integer.")
        
        if amount <= 0:
            raise ValueError("Amount must be positive and greater than 0.")
        
        self.free_calls += amount

# Part 4: Premium Image Processing Methods #
class PremiumImageProcessing(ImageProcessingTemplate):
    """
    Represents a paid tier of an image processor
    """

    def __init__(self):
        """
        Creates a new PremiumImageProcessing object

        # Check the expected cost
        >>> img_proc = PremiumImageProcessing()
        >>> img_proc.get_cost()
        50
        """
        # YOUR CODE GOES HERE #
        super().__init__()  
        premium_cost = 50
        self.cost = premium_cost

    def pixelate(self, image, block_dim):
        """
        Returns a pixelated version of the image, where block_dim is the size of 
        the square blocks.

        >>> img_proc = PremiumImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_pixelate = img_proc.pixelate(img, 4)
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_pixelate.png')
        >>> img_exp.pixels == img_pixelate.pixels # Check pixelate output
        True
        >>> img_save_helper('img/out/test_image_32x32_pixelate.png', img_pixelate)
        """
        pixels = image.pixels  # Assuming image has a `pixels` attribute
        height = len(pixels)
        width = len(pixels[0])

        # Create a copy of the image to apply changes
        pixelated_image = [row[:] for row in pixels]

        # Iterate over the image in blocks of size block_dim x block_dim
        for i in range(0, height, block_dim):
            for j in range(0, width, block_dim):
                # Initialize sums for the RGB channels
                r_sum, g_sum, b_sum = 0, 0, 0
                count = 0

                # Calculate the average RGB values for the block
                for y in range(i, min(i + block_dim, height)):
                    for x in range(j, min(j + block_dim, width)):
                        r, g, b = pixels[y][x]
                        r_sum += r
                        g_sum += g
                        b_sum += b
                        count += 1

                # Calculate the average of the RGB channels
                r_avg = r_sum // count
                g_avg = g_sum // count
                b_avg = b_sum // count

                # Replace all pixels in the block with the average values
                for y in range(i, min(i + block_dim, height)):
                    for x in range(j, min(j + block_dim, width)):
                        pixelated_image[y][x] = [r_avg, g_avg, b_avg]
        
        # Return the new pixelated image as an RGBImage object
        return RGBImage(pixelated_image)

    def edge_highlight(self, image):
        """
        Returns a new image with the edges highlighted

        >>> img_proc = PremiumImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_edge = img_proc.edge_highlight(img)
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_edge.png')
        >>> img_exp.pixels == img_edge.pixels # Check edge_highlight output
        True
        >>> img_save_helper('img/out/test_image_32x32_edge.png', img_edge)
        """
        nocolor_img = image.copy()

        # Convert the RGB image to a grayscale image using floor division
        for ith_row in range(len(nocolor_img.pixels)):
            for ith_col in range(len(nocolor_img.pixels[0])):
                nocolor_img.pixels[ith_row][ith_col]\
                 = sum(nocolor_img.pixels[ith_row][ith_col])//3

        #apply kernel
        nocolor_img_pixels = nocolor_img.pixels
        kernel = [[-1, -1, -1],
                 [-1, 8, -1],
                 [-1, -1, -1]
                 ]
        
        highlighted_pixels = []
        for ith_row in range(len(nocolor_img_pixels)):
            output_row = []
            for ith_col in range(len(nocolor_img_pixels[0])):
                value = 0
                for kern_x in range(len(kernel)):
                    for kern_y in range((len(kernel))):
                        #-1 cuz it has to be -1,-1 from the center
                        img_x_pos = ith_row - 1 + kern_x
                        img_y_pos = ith_col - 1 + kern_y
                        if 0 <= img_x_pos < nocolor_img.size()[0] and\
                         0 <= img_y_pos < nocolor_img.size()[1]:
                            value += nocolor_img_pixels[img_x_pos][img_y_pos]\
                             * kernel[kern_x][kern_y]
                if value < 0:
                    value = 0
                if value > 255:
                    value = 255
                output_row.append(value)
            highlighted_pixels.append(output_row)
        
        #convert back to RGB
        for ith_row in range(len(highlighted_pixels)):
            for ith_col in range(len(highlighted_pixels[0])):
                value = highlighted_pixels[ith_row][ith_col]
                highlighted_pixels[ith_row][ith_col] = [value,value,value]

        return RGBImage(highlighted_pixels)


# --------------------------------------------------------------------------- #

# YOU SHOULD NOT MODIFY THESE THREE METHODS

def audio_read_helper(path, visualize=False):
    """
    Creates an AudioWave object from the given WAV file
    """
    sample_width_check = 2
    with wave.open(path, "rb") as wav_file:
        num_frames = wav_file.getnframes()  # Total number of frames
        num_channels = wav_file.getnchannels()  # Number of channels (1 for mono, 2 for stereo)
        sample_width = wav_file.getsampwidth()  # Number of bytes per sample (e.g., 2 for 16-bit)
        
        # Read the frames as bytes
        raw_bytes = wav_file.readframes(num_frames)
        
        # Determine the format string for struct.unpack()
        fmt = f"{num_frames * num_channels}\
{'h' if sample_width == sample_width_check else 'B'}"
        
        # Convert bytes to a list of integers
        audio_data = list(struct.unpack(fmt, raw_bytes))

    return AudioWave(audio_data)


def audio_save_helper(path, audio, sample_rate = 44100):
    """
    Saves the given AudioWave instance to the given path as a WAV file
    """
    sample_rate = 44100  # 44.1 kHz standard sample rate
    num_channels = 1  # Mono
    sample_width = 2  # 16-bit PCM

    # Convert list to bytes
    byte_data = struct.pack(f"{len(audio.wave)}h", *audio.wave)
    with wave.open(path, "wb") as wav_file:
        wav_file.setnchannels(num_channels)
        wav_file.setsampwidth(sample_width)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(byte_data)


# def audio_visualizer(path, start=0, end=5):
#     """
#     Visualizes the given WAV file
#     x-axis: time (sec)
#     y-axis: wave amplitude
#     ---
#     Parameters: 
#         path (str): path to the WAV file
#         start (int): start timestamp in seconds, default 0
#         end (int): end timestamp in seconds, default 5
#     """
#     with wave.open(path, "rb") as wav_file:
#         sample_freq = wav_file.getframerate()  # Sample rate
#         n_samples = wav_file.getnframes()  # Total number of samples
#         duration = n_samples/sample_freq # Duration of audio, in seconds

#         if any([type(param) != int for param in [start, end]]):
#             raise TypeError("start and end should be integers.")
#         if (start < 0) or (start > duration) or (end < 0) or (end > duration) or start >= end:
#             raise ValueError(f"Invalid timestamp: start and end should be between 0 and {int(duration)}, and start < end.")
        
#         num_frames = wav_file.getnframes()  # Total number of frames
#         num_channels = wav_file.getnchannels()  # Number of channels (1 for mono, 2 for stereo)
#         sample_width = wav_file.getsampwidth()  # Number of bytes per sample (e.g., 2 for 16-bit)
        
#         # Extract audio wave as list
#         raw_bytes = wav_file.readframes(num_frames)
#         fmt = f"{num_frames * num_channels}{'h' if sample_width == 2 else 'B'}"
#         audio_data = list(struct.unpack(fmt, raw_bytes))

#         # Plot the audio wave
#         time = np.linspace(start, end, num=(end - start)*sample_freq)
#         audio_data = audio_data[start*sample_freq:end*sample_freq]
#         plt.figure(figsize=(15, 5))
#         plt.ylim([-32768, 32767])
#         plt.plot(time, audio_data)
#         plt.title(f'Audio Plot of {path} from {start}s to {end}s')
#         plt.ylabel('sound wave')
#         plt.xlabel('time (s)')
#         plt.xlim(start, end)
#         plt.show()


# --------------------------------------------------------------------------- #

# Part 5: Multimedia Processing
class AudioWave():
    """
        Represents audio through a 1-dimensional array of amplitudes
    """
    def __init__(self, amplitudes):
        self.wave = amplitudes

class PremiumPlusMultimediaProcessing(PremiumImageProcessing):
    """
        Represents the paid tier of multimedia processing
    """
    def __init__(self):
        """
        Creates a new PremiumPlusMultimediaProcessing object

        # Check the expected cost
        >>> multi_proc = PremiumPlusMultimediaProcessing()
        >>> multi_proc.get_cost()
        75
        """
        super().__init__()
        premium_plus_cost = 75
        self.cost = premium_plus_cost
    
    def reverse_song(self, audio):
        """
        Reverses the audio of the song.

        >>> multi_proc = PremiumPlusMultimediaProcessing()
        >>> audio = audio_read_helper('audio/one_summers_day.wav')
        >>> audio_reversed = multi_proc.reverse_song(audio)
        >>> audio_exp = audio_read_helper('audio/exp/one_summers_day_reversed.wav')
        >>> audio_exp.wave == audio_reversed.wave # Check reverse_song output
        True
        >>> audio_save_helper('audio/out/one_summers_day_reversed.wav', audio_reversed)
        """

        if not isinstance(audio, AudioWave):
            raise TypeError("audio must be an instance of AudioWave.")
        return AudioWave([audio.wave[i]\
 for i in range(len(audio.wave) - 1, -1, -1)])

    def slow_down(self, audio, factor):
        """
        Slows down the song by a certain factor.

        >>> multi_proc = PremiumPlusMultimediaProcessing()
        >>> audio = audio_read_helper('audio/one_summers_day.wav')
        >>> audio_slow = multi_proc.slow_down(audio, 2)
        >>> audio_exp = audio_read_helper('audio/exp/one_summers_day_slow.wav')
        >>> audio_exp.wave == audio_slow.wave # Check slow_down output
        True
        >>> audio_save_helper('audio/out/one_summers_day_slow.wav', audio_slow)
        """
        if not isinstance(audio, AudioWave):
            raise TypeError
        if not isinstance(factor, int):
            raise TypeError
        if factor <= 0:
            raise ValueError

        # Use list comprehension to slow down the audio by duplicating each sample
        slowed_samples = [sample for sample in audio.wave\
 for _ in range(factor)]

        return AudioWave(slowed_samples)

    def speed_up(self, audio, factor):
        """
        Speeds up the song by a certain factor.

        >>> multi_proc = PremiumPlusMultimediaProcessing()
        >>> audio = audio_read_helper('audio/one_summers_day.wav')
        >>> audio_sped_up = multi_proc.speed_up(audio, 2)
        >>> audio_exp = audio_read_helper('audio/exp/one_summers_day_sped_up.wav')
        >>> audio_exp.wave == audio_sped_up.wave # Check speed_up output
        True
        >>> audio_save_helper('audio/out/one_summers_day_sped_up.wav', audio_sped_up)
        """
        if not isinstance(audio, AudioWave):
            raise TypeError("Input must be an instance of AudioWave.")
        if not isinstance(factor, int):
            raise TypeError("Factor must be an integer.")
        if factor <= 0:
            raise ValueError("Factor must be a positive integer.")

        # Use list comprehension to select every (factor)-th sample
        sped_up_samples = [audio.wave[i]\
 for i in range(0, len(audio.wave), factor)]

        return AudioWave(sped_up_samples)

    def reverb(self, audio):
        """
        Adds a reverb/echo effect to the song.

        >>> multi_proc = PremiumPlusMultimediaProcessing()
        >>> audio = audio_read_helper('audio/one_summers_day.wav')
        >>> audio_reverb = multi_proc.reverb(audio)
        >>> audio_exp = audio_read_helper('audio/exp/one_summers_day_reverb.wav')
        >>> audio_exp.wave == audio_reverb.wave # Check reverb output
        True
        >>> audio_save_helper('audio/out/one_summers_day_reverb.wav', audio_reverb)
        """
        min_amplitude = -32768
        max_amplitude = 32767
        reverb_initial_count= 4
        if not isinstance(audio, AudioWave):
            raise TypeError
        filter = [1.0, 0.8, 0.6, 0.4, 0.2]
        return AudioWave([
            audio.wave[i] if i < reverb_initial_count else \
max(-32768, min(32767, round(sum(audio.wave[i - j] * filter[j]\
 for j in range(5)))))
            for i in range(len(audio.wave))
        ])

    def clip_song(self, audio, start, end):
        """
        Clips a song based on a specified start and end.
        
        >>> multi_proc = PremiumPlusMultimediaProcessing()
        >>> audio = audio_read_helper('audio/one_summers_day.wav')
        >>> audio_clipped = multi_proc.clip_song(audio, 30, 70)
        >>> audio_exp = audio_read_helper('audio/exp/one_summers_day_clipped.wav')
        >>> audio_exp.wave == audio_clipped.wave # Check clip_song output
        True
        >>> audio_save_helper('audio/out/one_summers_day_clipped.wav', audio_clipped)
        """
        percentage = 100
        if not isinstance(audio, AudioWave):
            raise TypeError("audio must be an instance of AudioWave.")
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("start and end must be integers.")
        if not (0 <= start <= percentage):
            raise ValueError("start must be between 0 and 100 inclusive.")
        if not (0 <= end <= percentage):
            raise ValueError("end must be between 0 and 100 inclusive.")
        
        total_samples = len(audio.wave)
        start_index = (total_samples * start) // percentage
        end_index = (total_samples * end) // percentage
        if end_index <= start_index:
            return AudioWave([])
        
        # Include both start_index and end_index by slicing to end_index + 1.
        return AudioWave(audio.wave[start_index:end_index+1])
class ImageKNNClassifier:
    """
    Represents a simple KNNClassifier
    """

    def __init__(self, k_neighbors):
        """
        Creates a new KNN classifier object
        """
        if k_neighbors <= 0:
            raise ValueError
        self.k_neighbors = k_neighbors
        self.data = None

    def fit(self, data):
        """
        Stores the given set of data and labels for later
        """
        if len(data) < self.k_neighbors:
            raise ValueError
        self.data = data

    def distance(self, image1, image2):
        """
        Returns the distance between the given images

        >>> img1 = img_read_helper('img/steve.png')
        >>> img2 = img_read_helper('img/knn_test_img.png')
        >>> knn = ImageKNNClassifier(3)
        >>> knn.distance(img1, img2)
        15946.312896716909
        """
        root_exponent = 0.5
        if not (isinstance(image1,RGBImage) and isinstance(image2,RGBImage)):
            raise TypeError()
        if not (image1.size() == image2.size()):
            raise ValueError()
        multiplier = 2
        sum_of_sq_diff = sum([(a-b)**multiplier for row1,row2 in\
 zip(image1.pixels,image2.pixels) for col1,col2 in zip(row1,row2)\
 for a,b in zip(col1,col2)])
        res = sum_of_sq_diff**root_exponent
        return res

    def vote(self, candidates):
        """
        Returns the most frequent label in the given list

        >>> knn = ImageKNNClassifier(3)
        >>> knn.vote(['label1', 'label2', 'label2', 'label2', 'label1'])
        'label2'
        """
        unique, counts = np.unique(candidates, return_counts=True)
        most_common = unique[np.argmax(counts)]
        return str(most_common)

    def predict(self, image):
        """
        Predicts the label of the given image using the labels of
        the K closest neighbors to this image

        The test for this method is located in the knn_tests method below
        """

        if self.data is None:
            raise ValueError\
            ("Training data not set. Please call fit() before predicting.")
        
        distances = [
            (train_img, label, self.distance(image, train_img))
            for train_img, label in self.data
        ]
        
        element = 2
        # Sort the distances by the computed distance (third element of each tuple)
        sorted_neighbors = sorted(distances, key=lambda tup: tup[element])
    
        nearest_labels = [label for _, label, _ \
        in sorted_neighbors[:self.k_neighbors]]
        
        return self.vote(nearest_labels)


def knn_tests(test_img_path):
    """
    Function to run knn tests

    >>> knn_tests('img/knn_test_img.png')
    'nighttime'
    """
    # Read all of the sub-folder names in the knn_data folder
    # These will be treated as labels
    path = 'knn_data'
    data = []
    for label in os.listdir(path):
        label_path = os.path.join(path, label)
        # Ignore non-folder items
        if not os.path.isdir(label_path):
            continue
        # Read in each image in the sub-folder
        for img_file in os.listdir(label_path):
            train_img_path = os.path.join(label_path, img_file)
            img = img_read_helper(train_img_path)
            # Add the image object and the label to the dataset
            data.append((img, label))

    # Create a KNN-classifier using the dataset
    knn = ImageKNNClassifier(5)

    # Train the classifier by providing the dataset
    knn.fit(data)

    # Create an RGBImage object of the tested image
    test_img = img_read_helper(test_img_path)

    # Return the KNN's prediction
    predicted_label = knn.predict(test_img)
    return predicted_label

    
    