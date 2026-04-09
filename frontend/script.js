const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

let snake = [{x: 200, y: 200}];
let dx = 20;
let dy = 0;
let food = {x: 100, y: 100};
let score = 0;

document.addEventListener("keydown", changeDirection);

function changeDirection(event) {
  const key = event.keyCode;
  if (key === 37 && dx === 0) { dx = -20; dy = 0; }
  if (key === 38 && dy === 0) { dx = 0; dy = -20; }
  if (key === 39 && dx === 0) { dx = 20; dy = 0; }
  if (key === 40 && dy === 0) { dx = 0; dy = 20; }
}

function drawSnake() {
  ctx.fillStyle = "lime";
  snake.forEach(part => ctx.fillRect(part.x, part.y, 20, 20));
}

function drawFood() {
  ctx.fillStyle = "red";
  ctx.fillRect(food.x, food.y, 20, 20);
}

function update() {
  const head = {x: snake[0].x + dx, y: snake[0].y + dy};

  if (head.x === food.x && head.y === food.y) {
    score++;
    document.getElementById("score").innerText = score;
    food = {
      x: Math.floor(Math.random()*20)*20,
      y: Math.floor(Math.random()*20)*20
    };
  } else {
    snake.pop();
  }

  snake.unshift(head);

  // collision
  if (head.x < 0 || head.y < 0 || head.x >= 400 || head.y >= 400 ||
      snake.slice(1).some(p => p.x === head.x && p.y === head.y)) {
    alert("Game Over! Score: " + score);
    saveScore(score);
    restartGame();
  }
}

function draw() {
  ctx.clearRect(0, 0, 400, 400);
  drawSnake();
  drawFood();
}

function gameLoop() {
  update();
  draw();
}

function restartGame() {
  snake = [{x: 200, y: 200}];
  dx = 20;
  dy = 0;
  score = 0;
  document.getElementById("score").innerText = score;
}

setInterval(gameLoop, 100);

function saveScore(score) {
  fetch("http://localhost:8000/save-score", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({score: score})
  });
}
