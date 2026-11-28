import win32com.client
import os

ppt = win32com.client.Dispatch("PowerPoint.Application")
deck_path = os.path.abspath("employee-leave/presentation/WorkforcePlan_BE_CSE_Major_Project.pptx")
out_dir = os.path.abspath("employee-leave/presentation/slides")
os.makedirs(out_dir, exist_ok=True)

pres = ppt.Presentations.Open(deck_path, WithWindow=False)

try:
    for i in range(1, pres.Slides.Count + 1):
        slide_img = os.path.join(out_dir, f"Slide_{i}.png")
        pres.Slides(i).Export(slide_img, "PNG", 1920, 1080)
        print(f"Exported Slide {i} -> {slide_img}")

    pdf_path = os.path.abspath("employee-leave/presentation/WorkforcePlan_BE_CSE_Major_Project.pdf")
    pres.SaveAs(pdf_path, 32) # 32 = ppSaveAsPDF
    print(f"Exported PDF -> {pdf_path}")
finally:
    pres.Close()
    ppt.Quit()

print("All exports completed successfully.")

