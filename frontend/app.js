const searchInput = document.getElementById("search-input");
const searchButton = document.getElementById("search-button");
const loadingState = document.getElementById("loading-state");
const errorState = document.getElementById("error-state");
const charactersGrid = document.getElementById("characters-grid");


async function fetchCharacters() {
    const query = searchInput.value.trim();

    if (!query) {
        errorState.textContent = "Por favor ingresa un término de búsqueda.";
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
            errorState.textContent = json.error || "Error al obtener los personajes.";
            errorState.hidden = false;
            return;
        }

        renderCharacters(json.data);
    } catch (error) {
        errorState.textContent = "No se pudo conectar con el servidor.";
        errorState.hidden = false;
    } finally {
        loadingState.hidden = true;
    }
}


function renderCharacters(characters) {
    if (characters.length === 0) {
        charactersGrid.innerHTML = "<p class=\"state\">No se encontraron personajes.</p>";
        return;
    }

}


searchButton.addEventListener("click", () => {
    fetchCharacters();
});