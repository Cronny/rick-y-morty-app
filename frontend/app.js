const searchInput = document.getElementById("search-input");
const searchButton = document.getElementById("search-button");
const loadingState = document.getElementById("loading-state");
const errorState = document.getElementById("error-state");
const charactersGrid = document.getElementById("characters-grid");

let currentCharacters = [];
let activeIndex = 0;


async function fetchCharacters() {
    const query = searchInput.value.trim();

    if (!query) {
        errorState.textContent = "Please enter a search term.";
        errorState.hidden = false;
        charactersGrid.innerHTML = "";
        return;
    }

    loadingState.hidden = false;
    errorState.hidden = true;
    charactersGrid.innerHTML = "";

    try {
        const response = await fetch(`http://localhost:5000/characters?search=${encodeURIComponent(query)}`);
        const json = await response.json();

        if (!response.ok) {
            errorState.textContent = json.error || "Error fetching characters.";
            errorState.hidden = false;
            return;
        }

        renderCharacters(json.data);
    } catch (error) {
        errorState.textContent = "Could not connect to the server.";
        errorState.hidden = false;
    } finally {
        loadingState.hidden = true;
    }
}


function renderCharacters(characters) {
    if (characters.length === 0) {
        charactersGrid.innerHTML = "<p class=\"state\">No characters found.</p>";
        return;
    }

    currentCharacters = characters;
    activeIndex = 0;
    renderCarousel();
}


function renderCarousel() {
    const total = currentCharacters.length;

    if (total === 0) {
        charactersGrid.innerHTML = "<p class=\"state\">No characters found.</p>";
        return;
    }

    const previousIndex = (activeIndex - 1 + total) % total;
    const nextIndex = (activeIndex + 1) % total;

    const previousCard = currentCharacters[previousIndex];
    const activeCard = currentCharacters[activeIndex];
    const nextCard = currentCharacters[nextIndex];

    charactersGrid.innerHTML = `
        <section class="carousel-shell" aria-label="Character Carousel">
            <button type="button" class="nav-arrow nav-arrow-left" id="prev-card" aria-label="Previous Character">&#10094;</button>

            <div class="card-track">
                ${buildCardMarkup(previousCard, "preview preview-left")}
                ${buildCardMarkup(activeCard, "active")}
                ${buildCardMarkup(nextCard, "preview preview-right")}
            </div>

            <button type="button" class="nav-arrow nav-arrow-right" id="next-card" aria-label="Next Character">&#10095;</button>
        </section>
    `;

    const prevButton = document.getElementById("prev-card");
    const nextButton = document.getElementById("next-card");

    prevButton.addEventListener("click", () => {
        activeIndex = (activeIndex - 1 + total) % total;
        renderCarousel();
    });

    nextButton.addEventListener("click", () => {
        activeIndex = (activeIndex + 1) % total;
        renderCarousel();
    });

    if (total === 1) {
        prevButton.disabled = true;
        nextButton.disabled = true;
    }
}


function buildCardMarkup(character, modifierClass) {
    const rarityClass = `rarity-${(character.rarity || "common").toLowerCase()}`;
    const rarityScore = Math.max(0, Number.parseInt(character.rarity_score, 10) || 0);
    const stars = "★".repeat(rarityScore);

    return `
        <article class="character-card ${rarityClass} ${modifierClass}">
            <header class="card-header">
                <h2>${character.name}</h2>
            </header>

            <div class="rarity-stars" aria-label="Rarity ${rarityScore} of 13" title="Rarity: ${rarityScore}">
                ${stars}
            </div>

            <img src="${character.image}" alt="${character.name}">

            <section class="card-info">
                <p><strong>Status:</strong> ${character.status}</p>
                <p><strong>Species:</strong> ${character.species}</p>
                <p><strong>Type:</strong> ${character.type || "?"}</p>
            </section>
        </article>
    `;
}


searchButton.addEventListener("click", () => {
    fetchCharacters();
});

searchInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        fetchCharacters();
    }
});