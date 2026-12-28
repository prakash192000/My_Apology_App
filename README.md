# A Note From Me

A small Streamlit app with a landing page and one page for each photo of your letter.

## Run it

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

Put the letter photos in `letter_pages/` in the order you want them displayed. Supported formats are PNG, JPG, JPEG, and WEBP. Files are sorted by name, so names such as `01.jpg`, `02.jpg`, and `03.jpg` keep the pages in order.
