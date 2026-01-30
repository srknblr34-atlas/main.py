<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Atlas Street Lab</title>

  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      background: linear-gradient(135deg,#ff914d,#ffde59);
      color: #222;
      text-align: center;
    }

    header {
      padding: 40px 20px;
      color: white;
    }

    h1 {
      font-size: 48px;
      margin: 0;
    }

    h2 {
      margin-top: 60px;
    }

    .container {
      max-width: 1100px;
      margin: auto;
      padding: 20px;
    }

    .cards {
      display: grid;
      grid-template-columns: repeat(auto-fit,minmax(250px,1fr));
      gap: 20px;
      margin-top: 30px;
    }

    .card {
      background: white;
      border-radius: 20px;
      padding: 20px;
      box-shadow: 0 8px 20px rgba(0,0,0,0.2);
      transition: 0.3s;
    }

    .card:hover {
      transform: scale(1.05);
    }

    button {
      background: #ff5757;
      color: white;
      border: none;
      padding: 12px 20px;
      border-radius: 10px;
      cursor: pointer;
      margin-top: 10px;
    }

    iframe {
      width: 100%;
      height: 400px;
      border-radius: 20px;
      margin-top: 20px;
    }

    footer {
      margin-top: 80px;
      padding: 20px;
      color: white;
    }
  </style>
</head>

<body>

<header>
  <h1>🔥 ATLAS STREET LAB</h1>
  <p>Dünyayı gezen • Yemek yapan • Kahraman ekip</p>
</header>

<div class="container">

  <!-- KARAKTERLER -->
  <h2>🚀 Karakterler</h2>

  <div class="cards">

    <div class="card">
      <h3>Atlas</h3>
      <p>Baharat gücü ustası. Lider ruhlu. Karabiber bombaları atar.</p>
    </div>

    <div class="card">
      <h3>Marti</h3>
      <p>Metal kanatlı mucit. Uçar, robotları hackler.</p>
    </div>

    <div class="card">
      <h3>Aron</h3>
      <p>Gözyaşı enerji gücü. Hem komik hem çok güçlü.</p>
    </div>

  </div>


  <!-- BÖLÜMLER -->
  <h2>🎬 Bölümler</h2>

  <div class="cards">

    <div class="card">
      <h3>Bölüm 1</h3>
      <p>Cidde Kabsa & Deniz Kaplumbağaları Kurtarma</p>
      <button onclick="loadVideo()">İzle</button>
    </div>

  </div>


  <!-- VİDEO ALANI -->
  <div id="videoArea"></div>

</div>

<footer>
  © 2026 Atlas Street Lab – Created by Chef Serkan 🚀
</footer>


<script>
  function loadVideo() {
    document.getElementById("videoArea").innerHTML =
      `<iframe src="https://www.youtube.com/embed/dQw4w9WgXcQ" allowfullscreen></iframe>`;
  }
</script>

</body>
</html>
client.run client.run(os.getenv('DISCORD_TOKEN'))
