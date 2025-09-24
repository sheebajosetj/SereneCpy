from flask import Flask, render_template

app = Flask(__name__) #This is the object that we are creating 

@app.route("/") # Decorator Root where it will establish a page

def home():# A function 
    return render_template("index.html")# This function returns the index.html page from 


if __name__ == "__main__": # Initiation of the class 
    app.run(debug = True)
