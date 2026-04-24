import fitz

doc = fitz.open("holerites_pagamento.pdf")
page = doc[0]

def on_click(event):
    if event.button == 1 and event.xdata and event.ydata:
        x, y = event.xdata, event.ydata
        print(f"X: {x:.2f}, Y: {y:.2f}")

pix = page.get_pixmap()
img = pix.pil_image()

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.imshow(img)
fig.canvas.mpl_connect("button_press_event", on_click)

plt.title("Clique no local onde quer inserir a data")
plt.axis("off")
plt.show()