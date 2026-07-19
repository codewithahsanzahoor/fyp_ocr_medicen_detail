import streamlit as st


def project_one():
    st.title("Project One")
    # Add code for project one
    import requests
    from pdf2image import convert_from_bytes
    import json
    import time
    from PIL import Image
    from pytesseract import image_to_string

    POPPLER_PATH = r"C:/program files/poppler-24.07.0-ocr/Library/bin"
    URL = "http://127.0.0.1:8000/extract_from_doc"

    st.title("Medical Data Extractor ")
    st.sidebar.title("MultiFunction Web App created by Ahsan Zahoor")

    file = st.file_uploader("Upload file", type="pdf")
    # image_file = st.file_uploader("Upload image", type=["jpg", "png", "jpeg"], key="image_file")

    col3, col4 = st.columns(2)

    with col3:
        file_format = st.radio(
            label="Select type of document",
            options=[
                "prescription",
                "patient_details",
                "ocr_general",
                "ocr_medicine_info",
            ],
            horizontal=True,
        )

    with col4:
        if file and st.button("Upload PDF", type="primary"):
            bar = st.progress(0)

            # Simulate a progress bar or tie it to actual process
            for percent in range(1, 101, 10):
                time.sleep(0.1)
                bar.progress(percent)

            # Upload file and payload
            payload = {"file_format": file_format}
            files = [("file", file.getvalue())]
            headers = {}

            response = requests.request(
                "POST", URL, headers=headers, data=payload, files=files
            )

            # Log the raw response for debugging purposes
            raw_response = response.content.decode("UTF-8")
            # st.write("Raw Response:", raw_response)  # Display raw response for inspection

            # Safely handle JSON or non-JSON responses
            try:

                data = json.loads(raw_response)  # Parse response to JSON

                if data["status"] == "success":
                    # Safely assign keys to session_state
                    for key, value in data["data"].items():
                        st.session_state[key] = value
                else:

                    st.error(f"API Error: {data['message']}")
            except json.JSONDecodeError:
                st.error(
                    "Failed to parse the response. Ensure the API returns valid JSON."
                )
                st.write(
                    "Raw Response for Debugging:", raw_response
                )  # Display raw response for further investigation

    # If a file is uploaded, display the pages
    if file:
        pages = convert_from_bytes(file.getvalue(), poppler_path=POPPLER_PATH)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Your file")
            for page_number, page in enumerate(pages):
                st.image(page, caption=f"Page {page_number + 1}")

        # Display extracted data if available
        with col2:
            # if 'patient_name' in st.session_state:
            #     st.subheader("Details")

            # Form display for extracted details based on the document type
            if file_format == "prescription":
                if (
                    "patient_name" in st.session_state
                    and st.session_state["patient_name"] is not None
                ):
                    name = st.text_input(
                        label="Name", value=st.session_state["patient_name"]
                    )
                if (
                    "patient_address" in st.session_state
                    and st.session_state["patient_address"] is not None
                ):
                    address = st.text_input(
                        label="Address", value=st.session_state["patient_address"]
                    )
                if (
                    "medicines" in st.session_state
                    and st.session_state["medicines"] is not None
                ):
                    medicines = st.text_input(
                        label="Medicines", value=st.session_state["medicines"]
                    )
                if (
                    "directions" in st.session_state
                    and st.session_state["directions"] is not None
                ):
                    directions = st.text_input(
                        label="Directions", value=st.session_state["directions"]
                    )
                if (
                    "refill" in st.session_state
                    and st.session_state["refill"] is not None
                ):
                    refill = st.text_input(
                        label="Refill", value=st.session_state["refill"]
                    )
            elif file_format == "patient_details":
                if (
                    "patient_name" in st.session_state
                    and st.session_state["patient_name"] is not None
                ):
                    name = st.text_input(
                        label="Name", value=st.session_state["patient_name"]
                    )
                if (
                    "phone_no" in st.session_state
                    and st.session_state["phone_no"] is not None
                ):
                    phone = st.text_input(
                        label="Phone No.", value=st.session_state["phone_no"]
                    )
                if (
                    "vaccination_status" in st.session_state
                    and st.session_state["vaccination_status"] is not None
                ):
                    vacc_status = st.text_input(
                        label="H epatitis B vaccination status",
                        value=st.session_state["vaccination_status"],
                    )
                if (
                    "medical_problems" in st.session_state
                    and st.session_state["medical_problems"] is not None
                ):
                    med_problems = st.text_input(
                        label="Medical Problems",
                        value=st.session_state["medical_problems"],
                    )
                if (
                    "has_insurance" in st.session_state
                    and st.session_state["has_insurance"] is not None
                ):
                    has_insurance = st.text_input(
                        label="Has patient taken insurance?",
                        value=st.session_state["has_insurance"],
                    )
            elif file_format == "ocr_general":
                extracted_text = st.text_area(
                    label="extracted_text",
                    value=st.session_state.get("extracted_text", ""),
                    height=200,
                )

            elif file_format == "ocr_medicine_info":
                extracted_text = st.session_state.get("extracted_text", {})
                if extracted_text:
                    medicines_info = extracted_text.get("medicines_info", {})
                    if medicines_info:
                        st.subheader("Medicine Details")
                        for medicine, info in medicines_info.items():
                            st.write(f"**{medicine}**:\n")
                            for key, value in info.items():
                                st.write(f"  **{key}**: {value}\n")

            # Clear session state after submission
            # Example session state data
            # st.session_state['example_key'] = 'example_value'

            # Display some session state data

            # current_state = {key: value for key, value in st.session_state.items() if key not in st.session_state.get("previous_states", []) and value is not None and value != ""}
            # st.write("Current session state:", current_state)

            # Button to clear session state
            # if st.button(label="Submit", type="primary"):
            #     # Clear session state
            #     for key in list(st.session_state.keys()):
            #         del st.session_state[key]
            #     st.success('Details successfully recorded.')
            #     st.session_state.clear()  # Ensure session state is cleared

            # # Display session state after clearing
            # st.write("Session state after clearing:", st.session_state) # Clear the session state

    # Process the uploaded image
    # if image_file:
    #     # Display the uploaded image
    #     st.image(image_file, caption="Uploaded Image")

    #     # Process the image (e.g., OCR, image processing, etc.)
    #     # For example, you can use the following code to perform OCR on the image
    #     image = Image.open(image_file)

    #     # Perform OCR on the image
    #     text = image_to_string(image)

    #     # Display the extracted text
    #     st.write("Extracted Text:")
    #     st.write(text)


def project_two():
    st.title("Project Two")
    # Add code for project two
    # -*- coding: utf-8 -*-
    """
    Created on Oct 12 2024

    @author: Ahsan Zahoor
    """

    # import torch
    import pytesseract
    from PIL import Image
    import cv2
    from pytesseract import Output
    import torch
    from bs4 import BeautifulSoup
    import requests

    # import json
    from transformers import T5Tokenizer, T5ForConditionalGeneration, T5Config
    import sentencepiece

    # import json
    # from transformers import T5Tokenizer, T5ForConditionalGeneration, T5Config
    model = T5ForConditionalGeneration.from_pretrained("t5-small")
    tokenizer = T5Tokenizer.from_pretrained("t5-small")

    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    def main():
        st.title("MultiFunction Web App")

        st.sidebar.title("MultiFunction Web App created by Ahsan Zahoor")
        for i in range(0, 2):
            st.sidebar.text(" \n")

        mode = st.sidebar.radio(
            "Which Mode you want to choose", ["Notebook", "Medicine"]
        )
        app_mode = st.sidebar.selectbox(
            "Choose the app mode",
            ["About the App", "Scan Notebook", "Translate", "Summarize"],
        )
        if app_mode == "About the App" and mode == "Notebook":
            st.header("The main featurs of this web app is :")
            st.markdown(
                "1. It can scan any handwritten text and can convert it to typed one."
            )
            st.markdown(
                "2. It can then translate the converted text into any language. (Right Now - Spanish and French)"
            )
            st.markdown(
                "3. If you want it can summarize the story/text/article you scanned."
            )
            st.markdown(
                "4. If you want to search or buy or to know about the description of any medicine then we can do it for you, and all you just need to do is to scan the medicine you have."
            )
            for i in range(0, 15):
                st.write(" \n")
            st.markdown("Made with ❤️ by Ahsan Zahoor ")
        elif app_mode == "Scan Notebook" and mode == "Notebook":
            st.header("Convert any handwritten text to typed one")
            st.write("\n")
            st.markdown("Choose Image of the notebook :")
            # st.button("Choose Image from your local machine")
            # Ask user to upload an image
            uploaded_file = st.file_uploader(
                "Choose an image...",
                type="jpg",
                help="Upload an image to convert to text",
            )
            if uploaded_file:
                # Open the uploaded image
                img = Image.open(uploaded_file)

                # Display the uploaded image
                image_button = st.button("Uploaded Image")
                if image_button:
                    st.image(img, caption="Uploaded Image.", use_column_width=True)

                # Convert the image to grayscale
                img = img.convert("L")

                # Perform OCR on the image
                text = pytesseract.image_to_string(img)

                # Display the converted text
                text_button = st.button("Converted Text")
                if text_button:
                    st.write(text)

                # Add some space between the output and the next input
                for i in range(0, 12):
                    st.write(" \n")

                st.markdown("Made with ❤️ by Ahsan Zahoor ")

        elif app_mode == "Summarize" and mode == "Notebook":
            # Set device to CPU
            device = torch.device("cpu")

            # Header for summarization mode
            st.header("Summarize any text/news/article/story of any length")

            # Add spacing
            for i in range(0, 3):
                st.write(" \n")

            # Input field for text to be summarized
            text = st.text_input("Enter your text here: ")

            # Button to trigger summary generation
            generate_summary = st.button("Generate Summary")

            if generate_summary:
                # Preprocess the input text by stripping whitespace
                preprocess_text = text.strip().replace("\n", "")

                # Prepare the text with the prompt for summarization
                t5_prepared_Text = "summarize: " + preprocess_text

                # Tokenize the prepared text
                tokenized_text = tokenizer.encode(
                    t5_prepared_Text, return_tensors="pt"
                ).to(device)

                # Generate summary using the model
                summary_ids = model.generate(
                    tokenized_text,
                    num_beams=4,  # Use beam search with 4 beams
                    no_repeat_ngram_size=2,  # Avoid repeating bigrams
                    min_length=30,  # Minimum length of the summary
                    max_length=200,  # Maximum length of the summary
                    early_stopping=True,  # Stop early if possible
                )

                output = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
                st.write(output)
            for i in range(0, 15):
                st.write(" \n")
            st.markdown("Made with ❤️ by Ahsan Zahoor ")
        elif app_mode == "Translate" and mode == "Notebook":
            device = torch.device("cpu")
            st.header("Translate any sentence to German or French or Spanish")
            for i in range(0, 3):
                st.write(" \n")
            text = st.text_input("Enter your text here: ")
            eng_ger = st.button("Translate English to German")
            eng_spa = st.button("Translate English to Spanish")
            eng_fre = st.button("Translate English to French")
            # Translate English to German
            if eng_ger:
                preprocess_text = text.strip().replace("\n", "")
                # Add the prompt for translation
                t5_prepared_Text = "translate English to German: " + preprocess_text
                # Tokenize the prepared text
                tokenized_text = tokenizer.encode(
                    t5_prepared_Text, return_tensors="pt"
                ).to(device)
                # Generate translation using the model
                summary_ids = model.generate(
                    tokenized_text,
                    num_beams=4,  # Use beam search with 4 beams
                    no_repeat_ngram_size=2,  # Avoid repeating bigrams
                    min_length=5,  # Minimum length of the translation
                    max_length=200,  # Maximum length of the translation
                    early_stopping=True,  # Stop early if possible
                )

                output = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
                st.write(output)
            elif eng_spa:
                preprocess_text = text.strip().replace("\n", "")
                t5_prepared_Text = "translate English to Spanish: " + preprocess_text
                tokenized_text = tokenizer.encode(
                    t5_prepared_Text, return_tensors="pt"
                ).to(device)
                summary_ids = model.generate(
                    tokenized_text,
                    num_beams=4,
                    no_repeat_ngram_size=2,
                    min_length=5,
                    max_length=200,
                    early_stopping=True,
                )

                output = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
                st.write(output)
            elif eng_fre:
                preprocess_text = text.strip().replace("\n", "")
                t5_prepared_Text = "translate English to French: " + preprocess_text
                tokenized_text = tokenizer.encode(
                    t5_prepared_Text, return_tensors="pt"
                ).to(device)
                summary_ids = model.generate(
                    tokenized_text,
                    num_beams=4,
                    no_repeat_ngram_size=2,
                    min_length=5,
                    max_length=200,
                    early_stopping=True,
                )

                output = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
                st.write(output)
            for i in range(0, 10):
                st.write(" \n")
            st.markdown("Made with ❤️ by Ahsan Zahoor ")

        for i in range(0, 3):
            st.sidebar.text(" \n")

        st.sidebar.markdown("Choose Option for Medicine:")
        medicine_mode = st.sidebar.selectbox(
            "Choose the mode for medicine ", ["None", "Know about Medicine"]
        )
        if medicine_mode == "Know about Medicine":
            st.header("Know details about your medicine through web scraping")
            med = st.text_input("Enter your medicine name here: ").lower()
            results = st.button("Search Button")
            if results:
                url = ""
                if med == "crocin" or med == "fever":
                    url = "https://www.webmd.com/drugs/2/drug-57595/paracetamol-oral/details"
                elif med == "alegra" or med == "allergy":
                    url = "https://www.webmd.com/drugs/2/drug-13821-2204/allegra-oral/fexofenadine-oral/details"
                elif med == "corona" or med == "chlororquine":
                    url = "https://www.webmd.com/drugs/2/drug-8633/chloroquine-oral/details"
                else:
                    st.error(
                        "Medicine not recognized. Please enter a valid medicine name."
                    )

                if url:  # Proceed only if a valid URL is set
                    hdr = {
                        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11",
                        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                        "Accept-Charset": "ISO-8859-1,utf-8;q=0.7,*;q=0.3",
                        "Accept-Encoding": "none",
                        "Accept-Language": "en-US,en;q=0.8",
                        "Connection": "keep-alive",
                    }

                    try:
                        # br = requests.get(url, headers=hdr)
                        # br.raise_for_status()  # Raise an error for bad responses
                        # soup = BeautifulSoup(br.text, "html.parser")

                        br = requests.get(url, headers=hdr)
                        br.raise_for_status()  # Raise an error for bad responses
                        soup = BeautifulSoup(br.text, "html.parser")
                        s2 = soup.find("div", {"class": "tab-content"})

                        # l=[]
                        # links=soup.find_all('h2',{'class':'title'})
                        # for i in links:
                        #     l.append(i.text)

                        l = []
                        links = soup.find_all("h2", {"class": "title"})
                        if links:
                            for i in links:
                                l.append(i.text)

                        # l1=[]
                        # content=soup.find_all('div',{'class':'monograph-content'})
                        # for i in content:
                        #     l1.append(i.text)

                        # print(l1)

                        l1 = []
                        content = soup.find_all("div", {"class": "monograph-content"})
                        if content:
                            for i in content:
                                l1.append(i.text)
                        # print(l1)

                        for i in range(len(l1) - 1):
                            m = l1[i].split("\n")
                            if len(m) > 2:
                                st.markdown(l[i])
                                for detail in m[1:]:
                                    print(detail)
                                    st.write(detail)
                            else:
                                st.markdown(l1[i])
                                st.write(l1[i])
                    except requests.RequestException as e:
                        st.error(f"An error occurred while fetching data: {e}")

    if __name__ == "__main__":
        main()


# Navigation
option = st.sidebar.selectbox("Choose a project", ("Project One", "Project Two"))

if option == "Project One":
    project_one()
elif option == "Project Two":
    project_two()
