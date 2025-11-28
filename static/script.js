// Character counter
const textarea = document.querySelector('textarea');
const charCount = document.getElementById('charCount');

if (textarea && charCount) {
  textarea.addEventListener('input', () => {
    charCount.textContent = `Characters: ${textarea.value.length}`;
  });
}

// Prevent empty submission
const form = document.querySelector('form');
form.addEventListener('submit', function (e) {
  const text = textarea.value.trim();
  if (!text) {
    e.preventDefault();
    alert("Please enter some news text before submitting.");
  } else {
    const spinner = document.getElementById('spinner');
    if (spinner) spinner.style.display = 'block';
  }
});

// Fade-in result
const result = document.getElementById('result');
if (result && result.textContent.trim() !== "") {
  result.classList.add('show');
}
