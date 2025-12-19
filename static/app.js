const API_URL = '/books';

// DOM Elements
const booksContainer = document.getElementById('booksContainer');
const addBookForm = document.getElementById('addBookForm');
const filterBtn = document.getElementById('filterBtn');
const resetBtn = document.getElementById('resetBtn');
const filterYearInput = document.getElementById('filterYear');

// Fetch and Display Books
async function fetchBooks(year = null) {
    try {
        let url = API_URL;
        if (year) {
            url = `${API_URL}/by-year?year=${year}`;
        }

        const response = await fetch(url);
        if (!response.ok) {
            throw new Error('Failed to fetch books');
        }

        const books = await response.json();
        renderBooks(books);
    } catch (error) {
        console.error('Error:', error);
        alert('Error loading books');
    }
}

// Render Books to DOM
function renderBooks(books) {
    booksContainer.innerHTML = '';

    if (books.length === 0) {
        booksContainer.innerHTML = '<p style="color: var(--text-secondary); grid-column: 1/-1; text-align: center;">No books found in your collection.</p>';
        return;
    }

    books.forEach(book => {
        const bookCard = document.createElement('div');
        bookCard.className = 'book-card';
        bookCard.innerHTML = `
            <div class="book-header">
                <div>
                    <h3 class="book-title">${book.title}</h3>
                    <p class="book-author">by ${book.author}</p>
                </div>
                <div class="book-rating">★ ${book.rating}</div>
            </div>
            <p class="book-description">${book.description}</p>
            <div class="book-footer">
                <span class="book-year">${book.published_date}</span>
                <button class="btn btn-delete" onclick="deleteBook(${book.id})">Delete</button>
            </div>
        `;
        booksContainer.appendChild(bookCard);
    });
}

// Add New Book
addBookForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const newBook = {
        title: document.getElementById('title').value,
        author: document.getElementById('author').value,
        rating: parseInt(document.getElementById('rating').value),
        published_date: parseInt(document.getElementById('year').value),
        description: document.getElementById('description').value
    };

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(newBook)
        });

        if (response.ok) {
            addBookForm.reset();
            fetchBooks(); // Refresh list
        } else {
            alert('Error adding book. Please check your inputs.');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error adding book');
    }
});

// Delete Book
async function deleteBook(id) {
    if (!confirm('Are you sure you want to delete this book?')) return;

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            fetchBooks(); // Refresh list
        } else {
            alert('Error deleting book');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error deleting book');
    }
}

// Filter Functionality
filterBtn.addEventListener('click', () => {
    const year = filterYearInput.value;
    if (year) {
        fetchBooks(year);
    }
});

resetBtn.addEventListener('click', () => {
    filterYearInput.value = '';
    fetchBooks();
});

// Initial Load
fetchBooks();

// Expose deleteBook to global scope for onclick attribute
window.deleteBook = deleteBook;
