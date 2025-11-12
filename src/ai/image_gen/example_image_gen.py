# Example Image Generation
from diffusers import StableDiffusionPipeline

def generate_image(prompt):
    pipe = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4")
    image = pipe(prompt).images[0]
    return image
