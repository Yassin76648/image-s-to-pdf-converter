import tkinter as tk
from tkinter import filedialog
from PIL import Image

# store selected images paths
images_paths = []

def select_images():
    # store image types in list
    image_types = [
    ("Image files", "*.jpg *.jpeg *.png *.webp *.gif *.bmp"),
    ("All files", "*.*")
    ]

    files_paths = filedialog.askopenfilenames(
        title="Select Images",
        initialdir="/", # Start directory (e.g., "C:/")
        filetypes= image_types
    )

    if files_paths:
        images_paths.clear()
        images_paths.extend(list(files_paths))

        status_label.config(text=f"{len(images_paths)} images selected")
        path_display_label.config(text=images_paths)

# convert the list of images to one pdf
def convert_to_pdf():

    if not images_paths:
        status_label.config(text="No Images Selected")
        return

    file_name = filedialog.asksaveasfilename(
    defaultextension=".pdf",
    filetypes=[("PDF files", "*.pdf")]
    )

    if not file_name:
        return
    images = []
    # Open each image in paths to save it to memory
    for path in images_paths:
        img = Image.open(path)
        # convert image to RGB (so pdf can hundel it)
        if img.mode != "RGB":
            img = img.convert("RGB")

        images.append(img)
    if images:
        images[0].save(
            file_name,
            save_all = True,
            append_images = images[1:]
        )

    status_label.config(text="PDF Created Successfully")
    images_paths.clear()
    path_display_label.config(text="")
# ---------------- GUI -------------------
# 1. Create the main window
root = tk.Tk()
root.title("Image to PDF Converter")
root.geometry("400x300")
root.resizable(True, True)

# 2. Create a frame for better organization
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# 3. Select Images Button (at the top)
select_button = tk.Button(
    main_frame, 
    text='Select Images', 
    command=select_images,
    height=2,
    width=20
)
select_button.pack(pady=(0, 10))

# 4. Status Label
status_label = tk.Label(
    main_frame, 
    text="No Images Selected",
    font=("Arial", 10)
)
status_label.pack(pady=(0, 10))

# 5. Path Display Label (expandable middle section)
path_display_label = tk.Label(
    main_frame, 
    justify="left", 
    anchor="nw", 
    wraplength=350,
    fg="blue",
    bg="#f0f0f0",
    relief="sunken",
    padx=10,
    pady=10
)
path_display_label.pack(pady=(0, 10), fill="both", expand=True)

# 6. Convert Button (at the bottom)
convert_btn = tk.Button(
    main_frame, 
    text='Convert To PDF', 
    command=convert_to_pdf,
    height=2,
    width=20,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold")
)
convert_btn.pack(pady=(10, 0))

# 7. Start the event loop
root.mainloop()