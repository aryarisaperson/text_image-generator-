import os, requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO

HF_API_KEY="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"

def image_from_text(prompt):
    link="https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers={"Authorization": f"Bearer {HF_API_KEY}"}
    payload={"inputs":prompt}
    response=requests.post(link, headers=headers, json=payload)
    if response.status_code==200:
        image=Image.open(BytesIO(response.content))
        return Image
    else:
        raise Exception(f"sorry,request failed with status code{response.status_code}:{response.text}")
    
def post_processing(image):
    enhancer=ImageEnhance.Brightness(image)
    bright_image=enhancer.enhance(1.2)
    enhancer=ImageEnhance.Contrast(bright_image)
    contrast=enhancer.enhance(1.3)
    soft_focus=contrast.filter(ImageFilter.GaussianBlur(radius=2))
    return soft_focus

def main():
    print("\n\n\n\n\n\n\n\n\nhi, welcome to texttoimage, AI edition!\n -This program generates an image from your request, type exit to quit...")
    while True:
        input=("enter your text here-").lower().strip()
        if input=="exit":
            print("farewell")
            break
        try:
            print("generating...")
            image=image_from_text(input)
            print("post processing...")
            processed=post_processing(image)
            processed.show()
            save=input("do you want to save our very beautiful image?(y/n)").strip().lower()
            if save=="y":
                file_name=input("ok, what is the name of ur file(without extension)")
                processed.save(f"{file_name}.png")
                print("👍")
            print(":) "*80)
        except Exception as e:
            print("sorry, an error ocured", e)

if __name__=="__main__":
    main()






