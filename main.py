from flask import Flask, request, jsonify, render_template_string
import boto3
import os

app = Flask(__name__)

TOPIC_ARN = os.getenv("TOPIC_ARN")
AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")

sns = boto3.client("sns", region_name=AWS_REGION)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>SNS Learner App</title>
<style>
body{
font-family:Arial;
margin:0;
background:#0f172a;
color:white;
}

header{
padding:30px;
text-align:center;
background:#1e293b;
}

.hero{
padding:60px;
text-align:center;
}

.hero h1{
font-size:42px;
}

.hero p{
font-size:18px;
color:#cbd5e1;
}

.signup-box{
margin-top:30px;
}

input{
padding:14px;
width:320px;
border:none;
border-radius:10px;
font-size:16px;
}

button{
padding:14px 25px;
border:none;
background:#3b82f6;
color:white;
font-size:16px;
border-radius:10px;
cursor:pointer;
}

.tiles{
display:flex;
justify-content:center;
gap:25px;
padding:50px;
flex-wrap:wrap;
}

.tile{
background:#1e293b;
padding:25px;
width:260px;
border-radius:16px;
box-shadow:0 10px 25px rgba(0,0,0,0.25);
}

.tile h3{
color:#60a5fa;
}

#msg{
margin-top:20px;
font-size:18px;
color:#22c55e;
}
</style>
</head>

<body>

<header>
<h2>SNS App From Learner</h2>
</header>

<section class="hero">
<h1>Subscribe to our AWS SNS Notification Service</h1>
<p>Learn how AWS SNS Topics, Subscribers and Notifications work in real-time.</p>

<div class="signup-box">
<input id="email" placeholder="Enter your email"/>
<button onclick="signup()">Subscribe</button>
</div>

<p id="msg"></p>
</section>

<section class="tiles">

<div class="tile">
<h3>Topic</h3>
<p>A central communication channel where messages are published.</p>
</div>

<div class="tile">
<h3>Subscribers</h3>
<p>Users receive notifications by email after confirming subscription.</p>
</div>

<div class="tile">
<h3>Publish</h3>
<p>Messages are broadcast to all confirmed subscribers instantly.</p>
</div>

<div class="tile">
<h3>Protocol</h3>
<p>SNS supports Email, SMS, Lambda, HTTP and SQS integrations.</p>
</div>

</section>

<script>
function signup(){
fetch('/signup',{
method:'POST',
headers:{'Content-Type':'application/json'},
body:JSON.stringify({
email:document.getElementById('email').value
})
})
.then(r=>r.json())
.then(d=>{
document.getElementById('msg').innerText=d.message
})
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return jsonify({"status":"healthy"})

@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    email = data.get("email")

    if not email:
        return jsonify({"message":"Email required"}),400

    sns.subscribe(
        TopicArn=TOPIC_ARN,
        Protocol="email",
        Endpoint=email
    )

    return jsonify({
        "message":"Confirmation email sent. Please confirm from inbox."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
