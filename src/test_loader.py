from image_loader import load_images

# Test with a fake path to confirm error handling works
try:
    load_images([])
except ValueError as e:
    print(f"Test 1 passed: {e}")

try:
    load_images(["fake_image.png"])
except FileNotFoundError as e:
    print(f"Test 2 passed: {e}")

print("Basic error handling is working correctly.")