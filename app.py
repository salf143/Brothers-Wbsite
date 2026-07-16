from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Quick Mobile Diesel Testing</title>

    <style>

        *{
            box-sizing:border-box;
            margin:0;
            padding:0;
            font-family:Arial;
        }

        body{
            background:#f5f7fb;
            color:#1a1a1a;
        }

        .hero{
            background:linear-gradient(135deg,#001B44,#002B70);
            color:white;
            padding:60px 30px;
            text-align:center;
        }

        .hero h1{
            font-size:60px;
            margin-bottom:15px;
        }

        .hero h2{
            color:#39B54A;
            margin-bottom:20px;
        }

        .hero p{
            font-size:28px;
            margin-bottom:30px;
        }

        .buttons{
            display:flex;
            justify-content:center;
            gap:15px;
            flex-wrap:wrap;
        }

        .btn{
            text-decoration:none;
            padding:15px 30px;
            border-radius:50px;
            font-weight:bold;
        }

        .green{
            background:#39B54A;
            color:white;
        }

        .white{
            background:white;
            color:#001B44;
        }

        .section{
            max-width:1200px;
            margin:auto;
            padding:60px 20px;
        }

        .card-container{
            display:grid;
            grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
            gap:20px;
        }

        .card{
            background:white;
            padding:30px;
            border-radius:20px;
            box-shadow:0 5px 15px rgba(0,0,0,.1);
        }

        .card h3{
            color:#001B44;
            margin-bottom:10px;
        }

        .banner{
            background:#39B54A;
            color:white;
            padding:50px;
            border-radius:25px;
            text-align:center;
        }

        .banner h1{
            margin-bottom:15px;
        }

        form{
            background:white;
            padding:30px;
            border-radius:20px;
            box-shadow:0 5px 15px rgba(0,0,0,.1);
        }

        input,textarea{
            width:100%;
            padding:15px;
            margin-top:10px;
            margin-bottom:20px;
            border-radius:10px;
            border:1px solid #ccc;
        }

        button{
            background:#001B44;
            color:white;
            border:none;
            padding:15px 30px;
            border-radius:10px;
            cursor:pointer;
        }

        footer{
            background:#001B44;
            color:white;
            text-align:center;
            padding:40px;
            margin-top:50px;
        }

    </style>
</head>

<body>

<div class="hero">

    <h1>Quick Mobile Diesel Testing</h1>

    <h2>Clean Truck Credential Tester</h2>

    <p>Mobile Service — We Come To You!</p>

    <div class="buttons">

        <a class="btn green" href="tel:5628433515">
            Call Now
        </a>

        <a class="btn white"
           href="sms:5628433515">
            Text Us
        </a>

        <a class="btn green"
           href="mailto:quickmobiledieseltesting@gmail.com">
            Email Us
        </a>

    </div>

</div>


<div class="section">

    <div class="banner">

        <h1>WE COME TO YOU</h1>

        <h2>Mobile Testing at Your Location</h2>

        <p>Home • Yard • Fleet • Business</p>

    </div>

</div>


<div class="section">

    <h1 style="text-align:center; margin-bottom:40px;">
        Our Services
    </h1>

    <div class="card-container">

        <div class="card">
            <h3>Clean Truck Check</h3>
            <p>State compliance testing for diesel vehicles.</p>
        </div>

        <div class="card">
            <h3>Fleet Services</h3>
            <p>Testing for multiple vehicles at one location.</p>
        </div>

        <div class="card">
            <h3>Mobile Testing</h3>
            <p>We travel directly to your home or business.</p>
        </div>

        <div class="card">
            <h3>Compliance Assistance</h3>
            <p>Helping customers stay compliant and avoid delays.</p>
        </div>

    </div>

</div>


<div class="section">

    <h1 style="margin-bottom:30px;">
        Request Service
    </h1>

    <form>

        <input placeholder="Full Name">

        <input placeholder="Company Name">

        <input placeholder="Phone Number">

        <input placeholder="Email Address">

        <input placeholder="Number of Trucks">

        <input type="date">

        <textarea
        placeholder="Tell us about your service needs.">
        </textarea>

        <button>
            Submit Request
        </button>

    </form>

</div>


<footer>

    <h2>Quick Mobile Diesel Testing</h2>

    <br>

    <p>(562) 843-3515</p>

    <p>
        quickmobiledieseltesting@gmail.com
    </p>

    <br>

    <h3>
        FAST • MOBILE • COMPLIANT
    </h3>

</footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
