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
	productSearch.placeholder = "Enter product name";
	productSearch.required = True;
	productSearch.type = "text";
	productSearch.classList.add(
		"p-2",
		"text-sm",
		"border",
		"border-gray-300",
		"rounded-md",
		"h-10",
		"bg-gray-50"
	);
	const productButton = document.createElement("button");
    productButton.id = "productbutton";
    productButton.type = "button";
    productButton.
	const productResults = document.createElement("div");
	const productCards = document.createElement("div");
}
