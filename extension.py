
file = input("File name: ").strip( ).lower( )

if not file.endswith((".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip")):
        print("application/octet-stream")


if file.endswith(".gif"):
        print("Image/gif")
elif file.endswith( ".jpg"):
        print("Image/jpg")
elif file.endswith( ".jpeg"):
        print("Image/jpeg")
elif file.endswith(".png"):
        print("Image/png")
elif file.endswith(".pdf"):
        print("Document/pdf")
elif file.endswith( ".txt"):
        print("Text/txt")
elif file.endswith(".zip"):
        print("Compressed/zip")

     

