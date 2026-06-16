import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
from sender import process_certificates

load_dotenv()

app = Flask(__name__)

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")


@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    error = None
    success = None

    if request.method == "POST":
        pdf_file = request.files.get("pdf_file")
        excel_file = request.files.get("excel_file")
        subject = request.form.get("subject")
        body_text = request.form.get("body_text")

        if not pdf_file or not excel_file:
            error = "لازم ترفعين ملف PDF وملف Excel."
        elif not SENDER_EMAIL or not APP_PASSWORD:
            error = "ملف .env ناقص. تأكدي من SENDER_EMAIL و APP_PASSWORD."
        else:
            try:
                report_df = process_certificates(
                    pdf_file,
                    excel_file,
                    SENDER_EMAIL,
                    APP_PASSWORD,
                    subject,
                    body_text
                )

                report = report_df.to_dict(orient="records")
                success = "تم تقسيم الشهادات وإرسالها بنجاح."

            except Exception as e:
                error = str(e)

    return render_template(
        "index.html",
        report=report,
        error=error,
        success=success
    )


if __name__ == "__main__":
    app.run(debug=True)