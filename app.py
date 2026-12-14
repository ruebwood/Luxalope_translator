from flask import Flask, render_template, request
from translator import translate

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
	original = ""
	result = ""

	if request.method == "POST":
		original = request.form.get("text", "")
		result = translate(original)

	return render_template(
		"index.html",
		original=original,
		result=result
	)

if __name__ == "__main__":
	app.run(debug=True)