import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Tic Tac Toe Game", page_icon="TTT", layout="centered")

st.title("Tic Tac Toe")
st.write("A polished browser-based OX game with two-player and AI modes.")

components.html(
    """
    <div class="game-shell">
      <div class="topbar">
        <div>
          <div class="label">Classic board game</div>
          <h2>Tic Tac Toe</h2>
        </div>
        <button id="reset">Reset</button>
      </div>

      <div class="controls">
        <button class="mode active" data-mode="ai">Player vs AI</button>
        <button class="mode" data-mode="human">Two players</button>
      </div>

      <div id="status" class="status">X starts</div>
      <div id="board" class="board"></div>
      <div class="score">
        <span>X wins: <b id="xScore">0</b></span>
        <span>O wins: <b id="oScore">0</b></span>
        <span>Draws: <b id="drawScore">0</b></span>
      </div>
    </div>

    <style>
      body { margin: 0; font-family: Inter, Arial, sans-serif; background: #f8fafc; color: #172033; }
      .game-shell { max-width: 560px; margin: 0 auto; padding: 24px; }
      .topbar { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #d6dce8; padding-bottom: 16px; }
      .label { color: #0f766e; font-size: 13px; font-weight: 800; text-transform: uppercase; }
      h2 { margin: 4px 0 0; font-size: 34px; line-height: 1.05; }
      button { border: 1px solid #cbd5e1; background: white; color: #172033; border-radius: 8px; padding: 10px 14px; font-weight: 800; cursor: pointer; }
      button:hover { border-color: #2563eb; }
      .controls { display: flex; gap: 10px; margin: 18px 0; }
      .mode.active { background: #2563eb; border-color: #2563eb; color: white; }
      .status { background: #eff6ff; border-left: 4px solid #2563eb; border-radius: 8px; padding: 12px 14px; font-weight: 800; margin-bottom: 18px; }
      .board { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; aspect-ratio: 1; }
      .cell { background: white; border: 2px solid #d6dce8; border-radius: 8px; font-size: clamp(48px, 16vw, 88px); font-weight: 900; color: #172033; display: grid; place-items: center; cursor: pointer; min-height: 100px; }
      .cell:hover { background: #f0fdfa; border-color: #0f766e; }
      .cell.x { color: #2563eb; }
      .cell.o { color: #be123c; }
      .cell.win { background: #dcfce7; border-color: #16a34a; }
      .score { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 18px; }
      .score span { background: white; border: 1px solid #d6dce8; border-radius: 8px; padding: 12px; text-align: center; color: #667085; }
      .score b { color: #172033; }
    </style>

    <script>
      const wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
      let board = Array(9).fill("");
      let current = "X";
      let locked = false;
      let mode = "ai";
      let score = {X: 0, O: 0, D: 0};

      const boardEl = document.getElementById("board");
      const statusEl = document.getElementById("status");

      function render() {
        boardEl.innerHTML = "";
        const winner = getWinner();
        board.forEach((value, index) => {
          const cell = document.createElement("button");
          cell.className = "cell " + value.toLowerCase();
          cell.textContent = value;
          if (winner && winner.line.includes(index)) cell.classList.add("win");
          cell.onclick = () => play(index);
          boardEl.appendChild(cell);
        });
      }

      function getWinner() {
        for (const line of wins) {
          const [a,b,c] = line;
          if (board[a] && board[a] === board[b] && board[a] === board[c]) return {player: board[a], line};
        }
        return null;
      }

      function finishIfNeeded() {
        const winner = getWinner();
        if (winner) {
          score[winner.player]++;
          document.getElementById(winner.player.toLowerCase() + "Score").textContent = score[winner.player];
          statusEl.textContent = winner.player + " wins";
          locked = true;
          render();
          return true;
        }
        if (board.every(Boolean)) {
          score.D++;
          document.getElementById("drawScore").textContent = score.D;
          statusEl.textContent = "Draw";
          locked = true;
          return true;
        }
        return false;
      }

      function play(index) {
        if (locked || board[index]) return;
        board[index] = current;
        if (finishIfNeeded()) return;
        current = current === "X" ? "O" : "X";
        statusEl.textContent = current + " turn";
        render();
        if (mode === "ai" && current === "O") setTimeout(aiMove, 220);
      }

      function aiMove() {
        const empty = board.map((v, i) => v ? null : i).filter(v => v !== null);
        const move = findSmartMove("O") ?? findSmartMove("X") ?? (board[4] ? null : 4) ?? empty[Math.floor(Math.random() * empty.length)];
        play(move);
      }

      function findSmartMove(player) {
        for (let i = 0; i < 9; i++) {
          if (!board[i]) {
            board[i] = player;
            const win = getWinner();
            board[i] = "";
            if (win) return i;
          }
        }
        return null;
      }

      function resetBoard() {
        board = Array(9).fill("");
        current = "X";
        locked = false;
        statusEl.textContent = "X starts";
        render();
      }

      document.getElementById("reset").onclick = resetBoard;
      document.querySelectorAll(".mode").forEach(button => {
        button.onclick = () => {
          document.querySelectorAll(".mode").forEach(b => b.classList.remove("active"));
          button.classList.add("active");
          mode = button.dataset.mode;
          resetBoard();
        };
      });

      render();
    </script>
    """,
    height=780,
)
