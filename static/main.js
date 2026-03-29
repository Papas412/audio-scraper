const bookList = document.getElementById('book-list');
const playerContainer = document.getElementById('player-container');
const audioPlayer = document.getElementById('audio-player');
const currentTitle = document.getElementById('current-title');

async function fetchBooks() {
    const response = await fetch('/books');
    const books = await response.json();
    bookList.innerHTML = books.map((book, index) => `
        <li class="book-item">
            <span class="book-name">${book.name}</span>
            <button onclick="playBook(${index}, '${book.name}')" id="btn-${index}">Play</button>
        </li>
    `).join('');
}

async function playBook(index, name) {
    const btn = document.getElementById(`btn-${index}`);
    const originalText = btn.innerHTML;
    btn.innerHTML = 'Fetching... <div class="loader" id="loader-' + index + '" style="display:inline-block"></div>';
    btn.disabled = true;

    try {
        const response = await fetch(`/audio/${index}`);
        const data = await response.json();
        if (!response.ok) {
            alert(data.detail || 'Could not load audio.');
            return;
        }
        if (data.audio_url) {
            currentTitle.innerText = name;
            audioPlayer.src = data.audio_url;
            playerContainer.style.display = 'flex';
            audioPlayer.play();
        } else {
            alert('Could not find audio for this book.');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while fetching the audio.');
    } finally {
        btn.innerHTML = originalText;
        btn.disabled = false;
    }
}

fetchBooks();
