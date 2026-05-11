from dotenv import load_dotenv
from huggingface_hub import InferenceClient
import io
import os
from PIL import Image

load_dotenv()


client=InferenceClient(token=os.getenv("HF_API_KEY"))

prompt="a father and son sitting on a bench in a park, enjoying the sunset, with vibrant colors and a serene atmosphere"
image=client.text_to_image(
    prompt=prompt,
    model='stabilityai/stable-diffusion-xl-base-1.0'
                         )
output_path="father_son.png"
image.save(output_path)
print(f"Image saved successfully: {output_path}")
