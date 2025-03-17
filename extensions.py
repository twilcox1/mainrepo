a = input("What is the file type? ").strip().casefold()

if a.endswith(".gif"):
    print("image/gif")
elif a.endswith(".png"):
    print("image/png")
elif a.endswith((".jpg", "jpeg")):
    print("image/jpeg")
elif a.endswith(".pdf"):
    print("application/pdf")
elif a.endswith(".zip"):
    print("application/zip")
elif a.endswith(".txt"):
    print("text/plain")
else:
    print("application/ocete-stream")



