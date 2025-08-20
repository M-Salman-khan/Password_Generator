from flask import Flask,request,jsonify,send_from_directory
import random as rand
import string
app = Flask(__name__)
 
@app.route('/')
def home():
    return send_from_directory("template","index.html")
@app.route('/get_password',methods=["POST"])
def get_password():
    data = request.get_json()
    n=int(data.get("length"))

    special_char=list(string.punctuation)
    lower_case_char=list(string.ascii_lowercase)
    upper_case_char=list(string.ascii_uppercase)
    number = ['1','2','3','4','5','6','7','8','9','0']
    password=""

    all_possible_way=(lower_case_char)+ (lower_case_char)+upper_case_char+ (special_char)+ number
    for i in range(n):
        password+=rand.choice(all_possible_way)
    return jsonify(password)

if __name__ == '__main__':
    app.run(debug=True)
