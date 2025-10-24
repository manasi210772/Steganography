# Steganography from Scratch in Python

This project demonstrates a **basic image steganography** implementation in Python, where a secret message can be hidden inside an image and later revealed. Unlike using pre-built libraries, this implementation is created **from scratch** for educational purposes.

---

## Features

- Hide a text message inside an image.
- Reveal the hidden message from the image.
- Works with standard RGB images.

---

## Notes

1. While Python has existing libraries for steganography (like `steganography`, `stepic`, etc.), this project implements the functionality **from scratch** to understand the underlying process.  


2. During development, the input images were sometimes of type `RGBA`. To ensure compatibility, images are converted to `RGB` before processing.  

---
## How It Works

Steganography is the art of hiding a message within another, non-secret message or object. In this case, we use an image.

This script uses the **LSB (Least Significant Bit)** method:

1.  **Hiding:**
    *  The secret message is converted into a binary string.
    * A special `END_MARKER` ("1111111111111110") is added to the end of this binary string. This marker tells the `reveal` function when to stop reading.
    * The script iterates through the image, pixel by pixel.
    * For each pixel's **Red**, **Green**, and **Blue** color values, it replaces the *least significant bit* with a bit from the secret message.
    * This change is so small that it's invisible to the human eye.
    ### Select image and hide the message   
    ![Hide Text](./Screenshots/Screenshot1.png)

    ### Download image with hidden message  
    ![Download Image](./Screenshots/Screenshot2.png)


2.  **Revealing:**
    * The script reads the image pixel by pixel.
    * It extracts *only* the least significant bit from each Red, Green, and Blue value.
    * It combines these bits to re-form the binary string.
    * When it finds the `END_MARKER`, it stops.
    * The script then converts the reconstructed binary string (without the marker) back into text.
    
    ### Reveal hidden message from selected image   
    ![](./Screenshots/Screenshot3.png)
## Requirements

* Python 3
* Pillow (PIL)

You can install the only requirement with:
```bash
pip install Pillow