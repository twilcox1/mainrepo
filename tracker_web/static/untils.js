function createProductDom() {
	const productElements = document.createElement("div");
	productElements.id = "productelements";
	productElements.classList.add(
		"item-stretch",
		"flex",
		"animate-in",
		"fade-in",
		"slide-in-from-bottom-48"
	);
	const productSearch = document.createElement("input");
	productSearch.id = "productsearch";
    productSearch.placeholder = "Enter product name"
    productSearch.required = True
    productSearch.classList.add("")
	const productButton = document.createElement("button");
	const productResults = document.createElement("div");
	const productCards = document.createElement("div");
}
