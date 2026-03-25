const searchInput = document.getElementById("search-input");
const searchButton = document.getElementById("search-button");
const loadingState = document.getElementById("loading-state");
const errorState = document.getElementById("error-state");
const charactersGrid = document.getElementById("characters-grid");


async function fetchCharacters() {
    const query = searchInput.value.trim();

    loadingState.hidden = false;
    errorState.hidden = true;

    try {
        // TODO: completar llamada al backend y procesar la respuesta
        await fetch(`http://localhost:5000/characters?search=${encodeURIComponent(query)}`);
        charactersGrid.innerHTML = "<!-- TODO: render characters -->";
    } catch (error) {
        // TODO: mostrar mensaje real de error
        errorState.hidden = false;
    } finally {
        loadingState.hidden = true;
    }
}


searchButton.addEventListener("click", () => {
    // TODO: agregar validaciones y actualizar la UI con la respuesta real
    fetchCharacters();
});