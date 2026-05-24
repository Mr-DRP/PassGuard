function getCookie(name) {
  let value = `; ${document.cookie}`;
  let parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(';').shift();
}

const lengthSlider = document.getElementById('length');
const lengthDisplay = document.getElementById('length-display');
const generateBtn = document.getElementById('generate-btn');
const resultInput = document.getElementById('result');
const copyBtn = document.getElementById('copy-btn');

lengthSlider.addEventListener('input', () => {
  lengthDisplay.textContent = lengthSlider.value;
});

generateBtn.addEventListener('click', async () => {
  const res = await fetch('/generator/api/generate/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify({
      length: parseInt(lengthSlider.value),
      uppercase: document.getElementById('uppercase').checked,
      numbers: document.getElementById('numbers').checked,
      symbols: document.getElementById('symbols').checked,
    }),
  });
  const data = await res.json();
  resultInput.value = data.password;
});

copyBtn.addEventListener('click', () => {
  if (!resultInput.value) return;
  navigator.clipboard.writeText(resultInput.value).then(() => {
    copyBtn.textContent = 'Copied!';
    setTimeout(() => (copyBtn.textContent = 'Copy'), 2000);
  });
});
