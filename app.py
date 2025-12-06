from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/feedback", methods=["POST", "GET"])
def feedback():
   if request.method == "POST":
      name = request.form.get("username") # It will not return error
      # request.form["key"]
      message = request.form.get("message")

      return render_template("thankyou.html", user=name, message=message)
   
   return render_template("feedback.html")