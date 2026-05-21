function getCookie(name) {
  let value = `; ${document.cookie}`;
  let parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(';').shift();
}

const passwordInput = document.getElementById('password');
const bar = document.getElementById('strength-bar');
const label = document.getElementById('strength-label');
const entropyDiv = document.getElementById('entropy');
const hibpDiv = document.getElementById('hibp-result');
const warningsDiv = document.getElementById('warnings');
const suggestionsDiv = document.getElementById('suggestions');

let debounceTimer;

passwordInput.addEventListener('input', function () {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(async () => {
    const password = passwordInput.value;

    if (!password) {
      bar.style.width = '0%';
      label.textContent = 'Enter a password';
      entropyDiv.textContent = '';
      hibpDiv.innerHTML = '';
      warningsDiv.innerHTML = '';
      suggestionsDiv.innerHTML = '';
      return;
    }

    const res = await fetch('/analyser/api/analyse/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken'),
      },
      body: JSON.stringify({ password }),
    });

    const data = await res.json();
    const pct = (data.score / 7) * 100;

    bar.style.width = pct + '%';
    label.textContent = data.label + ' (' + data.score + '/7)';

    bar.className = 'progress-bar';
    if (data.label === 'Strong') bar.classList.add('bg-success');
    else if (data.label === 'Moderate') bar.classList.add('bg-warning');
    else bar.classList.add('bg-danger');

    entropyDiv.textContent = 'Entropy: ' + data.entropy + ' bits';

    if (data.hibp_result.toLowerCase().includes('breach')) {
      hibpDiv.innerHTML = '<span class="badge bg-danger">&#9888; ' + data.hibp_result + '</span>';
    } else {
      hibpDiv.innerHTML = '<span class="badge bg-success">&#9989; ' + data.hibp_result + '</span>';
    }

    warningsDiv.innerHTML = data.warnings
      .map(w => '<div class="text-danger">&#9888; ' + w + '</div>')
      .join('');

    suggestionsDiv.innerHTML = data.suggestions
      .map(s => '<div class="text-info">&#128161; ' + s + '</div>')
      .join('');
  }, 300);
});
