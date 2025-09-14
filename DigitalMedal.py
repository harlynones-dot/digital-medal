from PIL import Image, ImageDraw, ImageFont


img = Image.new("RGB", (400, 500), (200, 180, 255))  # light purple
draw = ImageDraw.Draw(img)


draw.ellipse([140, 290, 260, 410], fill="gold", outline="black", width=5)


medal_top_center = (200, 290)

draw.polygon([(175, 150), (185, 150), (medal_top_center[0]-15, medal_top_center[1]-5), (medal_top_center[0]-15, medal_top_center[1]-5)], fill=(180,0,0))
draw.polygon([(185, 150), (195, 150), (medal_top_center[0]-5, medal_top_center[1]-5), (medal_top_center[0]-5, medal_top_center[1]-5)], fill=(255,255,255))
draw.polygon([(195, 150), (205, 150), (medal_top_center[0]+5, medal_top_center[1]-5), (medal_top_center[0]+5, medal_top_center[1]-5)], fill=(0,0,180))

draw.polygon([(205, 150), (215, 150), (medal_top_center[0]+5, medal_top_center[1]-5), (medal_top_center[0]+5, medal_top_center[1]-5)], fill=(180,0,0))
draw.polygon([(215, 150), (225, 150), (medal_top_center[0]+15, medal_top_center[1]-5), (medal_top_center[0]+15, medal_top_center[1]-5)], fill=(255,255,255))
draw.polygon([(225, 150), (235, 150), (medal_top_center[0]+25, medal_top_center[1]-5), (medal_top_center[0]+25, medal_top_center[1]-5)], fill=(0,0,180))

try:
    font = ImageFont.truetype("arial.ttf", 20)
except:
    font = ImageFont.load_default()

draw.multiline_text((200, 350), "Best\nCheer\nSquad", fill="black", font=font, anchor="mm", align="center")

img.save("CSCOMSCIE3_3B_OnesHarlyn_Activity1.png")
img.show()
