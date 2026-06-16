import os
import tempfile
import smtplib
import pandas as pd
import fitz  # PyMuPDF
from email.message import EmailMessage


def send_email(sender_email, app_password, receiver_email, subject, body_text, attachment_path):
    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject

    # نص عادي احتياط
    msg.set_content(body_text)

    # نسخة HTML مرتبة
    html_body = f"""
    <html>
    <body dir="rtl" style="
        font-family: Calibri, Arial, sans-serif;
        font-size: 11pt;
        color: #000000;
        text-align: right;
        line-height: 1.8;
    ">
        <p>{body_text.replace(chr(10), "<br>")}</p>
    </body>
    </html>
    """

    msg.add_alternative(html_body, subtype="html")

    with open(attachment_path, "rb") as file:
        file_data = file.read()
        file_name = os.path.basename(attachment_path)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename=file_name
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)


def process_certificates(
    pdf_file,
    excel_file,
    sender_email,
    app_password,
    subject,
    body_text,
    progress_callback=None
):
    report = []

    with tempfile.TemporaryDirectory() as temp_dir:
        pdf_path = os.path.join(temp_dir, "certificates.pdf")
        excel_path = os.path.join(temp_dir, "students.xlsx")
        output_dir = os.path.join(temp_dir, "output")

        os.makedirs(output_dir, exist_ok=True)

        # حفظ الملفات المرفوعة مؤقتًا
        with open(pdf_path, "wb") as f:
            f.write(pdf_file.read())

        with open(excel_path, "wb") as f:
            f.write(excel_file.read())

        students = pd.read_excel(excel_path)

        if "Full Name" not in students.columns or "Email" not in students.columns:
            raise ValueError("ملف Excel لازم يحتوي على الأعمدة: Full Name و Email")

        pdf = fitz.open(pdf_path)

        for page_number in range(len(pdf)):
            page = pdf[page_number]
            text = page.get_text()

            matched_name = None
            matched_email = None

            for _, row in students.iterrows():
                name = str(row["Full Name"]).strip()
                email = str(row["Email"]).strip()

                if name and name in text:
                    matched_name = name
                    matched_email = email
                    break

            if matched_name:
                safe_name = matched_name.replace(" ", "_")
                output_path = os.path.join(output_dir, f"{safe_name}.pdf")

                # حفظ صفحة الشهادة كملف PDF منفصل
                new_pdf = fitz.open()
                new_pdf.insert_pdf(pdf, from_page=page_number, to_page=page_number)
                new_pdf.save(output_path)
                new_pdf.close()

                try:
                    final_body = body_text.replace("{{name}}", matched_name)

                    send_email(
                        sender_email=sender_email,
                        app_password=app_password,
                        receiver_email=matched_email,
                        subject=subject,
                        body_text=final_body,
                        attachment_path=output_path
                    )

                    status = "Sent"

                except Exception as e:
                    status = f"Email failed: {e}"

                report.append({
                    "Page": page_number + 1,
                    "Name": matched_name,
                    "Email": matched_email,
                    "Status": status
                })

            else:
                report.append({
                    "Page": page_number + 1,
                    "Name": "",
                    "Email": "",
                    "Status": "Name not found"
                })

            if progress_callback:
                progress_callback((page_number + 1) / len(pdf))

        pdf.close()

    return pd.DataFrame(report)