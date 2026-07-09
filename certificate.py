from flask import Flask,request,render_template_string

app = Flask(__name__)


@app.route("/", methods=["GET","POST"])
def home():

    certificate=""

    if request.method=="POST":

        name=request.form["name"]
        course=request.form["course"]

        certificate = f"""
        <div class='certificate'>
        <h1> CERTIFICATE</h1>
        <h3>This Certificate is Proudly Presented To</h3>
        <h2>{name}</h2>
        <p>Successfully Completing</p>
        <h2>{course}</h2>
        <h3>Digital Shende,Satara</h3>
        </div>
        """

    return render_template_string("""

<html

<head>

<title>Certificate Generator</title>

<style>

body{
font-family:Arial;
background:#f2f2f2;
text-align:center;
}

form{
background:white;
width:350px;
margine:auto;
padding:20px;
border-radius:10px;
box-shadow:0 0 10px gray;
}

input,button{
width:90%;
padding:10px;
margine:8px;
}

button{
background:green;
color:white;
border:none;
cursor:pointer;
}

.certificate{
margine:30px auto;
padding:20px;
width:700px;
background:#fff8dc;
border:8px solid goldenrod;
border-radius:10px
}

</style>

<script>

function validate(){

lat name=document.getElementById("name").value;

if(name==""){
alert("Enter Student Name");
return false;
}

return true;

}

</script>

</head>

<body>

<h2> Certificate Generator</h2>

<form method="POST" onsubmit="return validate()">

<input
id="name"
name="name"
placeholder="Student Name"
required>

<input
name="course"
placeholder="Course Name"
required>

<button>Generate Certificate</button>

</form>

{{certificate|safe}}

</body>

</html>

""",certificate=certificate)

app.run(debug=True)