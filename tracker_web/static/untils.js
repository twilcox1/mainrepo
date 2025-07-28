export function createLocationButton() {
	const bigDiv = document.getElementById("bigdiv");
	let locationButton = document.getElementById("locationbutton");
	if (!locationButton) {
		locationButton = document.createElement("button");
		locationButton.id = "locationbutton";
		locationButton.classList.add(
			"fixed",
			"top-20",
			"right-4",
			"z-50",
			"bg-blue-600",
			"text-white",
			"p-3",
			"rounded-full",
			"shadow-md",
			"hover:bg-blue-900",
			"transition-all"
		);
		locationButton.innerHTML = `<img src="/static/location.svg" alt="locationbutton" class="w-6 h-6" />`;
		bigDiv.appendChild(locationButton);
	}
}
export function createCart() {
	let cart = document.getElementById("cartbutton");
	const bigDiv = document.getElementById("bigdiv");
	const cartbutton = document.createElement("button");
	let doesdivexist = doesResultsExist();
	if (doesdivexist) {
		doesdivexist.replaceChildren();
	}
	cartbutton.id = "cartbutton";
	cartbutton.classList.add(
		"fixed",
		"top-4",
		"right-4",
		"z-50",
		"bg-blue-600",
		"text-white",
		"p-3",
		"rounded-full",
		"shadow-md",
		"hover:bg-blue-900",
		"transition-all"
	);
	cartbutton.innerHTML = `<img src="/static/cart.svg" alt="cart" class="w-6 h-6" />`;
	cartbutton.addEventListener("click", () => {
		changeSearchHabit("history");
		doesResultsExist();
		fetch("/load-products")
			.then((res) => res.json())
			.then((data) => {
				const uniqueStores = data.unique_stores;
				const productList = data.product_list;

				createCurrentlyTracked(uniqueStores, productList);
			});
		cartbutton.remove();
		createSearch();
	});
	bigDiv.appendChild(cartbutton);
}

export function createSearch() {
	let cartButton = document.getElementById("cartbutton");
	const bigDiv = document.getElementById("bigdiv");
	const searchButton = document.createElement("button");
	let doesdivexist = document.getElementById("resultscontainer");
	if (doesdivexist) {
		doesdivexist.replaceChildren();
	}
	searchButton.id = "searchbutton";
	searchButton.classList.add(
		"fixed",
		"top-4",
		"right-4",
		"z-50",
		"bg-blue-600",
		"text-white",
		"p-3",
		"rounded-full",
		"shadow-md",
		"hover:bg-blue-900",
		"transition-all"
	);
	searchButton.innerHTML = `<img src="/static/searchbutton.svg" alt="searchbutton" class="w-6 h-6" />`;
	searchButton.addEventListener("click", () => {
		searchButton.remove();
		createCart();
		changeSearchHabit();
	});
	bigDiv.appendChild(searchButton);
}

function createResultsContainer() {
	createCart();
	createLocationButton();
	const productElements = document.getElementById("productelements");
	const resultsContainer = document.createElement("div");
	resultsContainer.id = "resultscontainer";
	resultsContainer.classList.add(
		"opacity-0",
		"transition-all",
		"duration-500",
		"grid",
		"grid-cols-3",
		"bg-gray-300",
		"rounded",
		"p-1",
		"mt-0.5",
		"font-poppins",
		"min-h-[1082px]",
		"min-w-[1140px]",
		"max-w-[1200px]",
		"ease-in-out",
		"overflow-y-auto",
		"max-h-[1082px]",
		"overflow-x-hidden",
		"items-start",
		"justify-items-start",
		"gap-4",
		"[grid-auto-rows:min-content]",
		"grid-flow-dense"
	);
	productElements.appendChild(resultsContainer);
	void resultsContainer.offsetHeight;
	requestAnimationFrame(() => {
		resultsContainer.classList.remove("opacity-0");
		resultsContainer.classList.add(
			"animate-in",
			"fade-in",
			"slide-in-from-bottom-48"
		);
	});
	return resultsContainer;
}

export function createProductSearch(mode = "newsearch") {
	const bigDiv = document.getElementById("bigdiv");
	if (!bigDiv) return;
	const productElements = getProductElements("manual");
	const productSearch = document.createElement("input");
	productSearch.id = "productsearch";
	productSearch.placeholder = "Enter product name";
	productSearch.required = true;
	productSearch.type = "text";
	productSearch.classList.add(
		"p-2",
		"text-sm",
		"border",
		"border-gray-300",
		"rounded-md",
		"h-10",
		"bg-gray-50",
		"font-poppins"
	);
	const productButton = document.createElement("button");
	productButton.id = "productbutton";
	productButton.type = "button";
	productButton.textContent = "Search";
	productButton.classList.add(
		"h-10",
		"bg-blue-500",
		"text-white",
		"rounded",
		"hover:bg-blue-900",
		"p-1",
		"text-sm",
		"shadow-md",
		"mt-1",
		"font-poppins"
	);
	productElements.appendChild(productSearch);
	productElements.appendChild(document.createTextNode(" "));
	productElements.appendChild(productButton);

	setTimeout(() => {
		bigDiv.appendChild(productElements);
	}, 50);

	if (mode === "newsearch") {
		productButton.addEventListener("click", () => {
			const searchvalue = document.getElementById("productsearch").value;
			let doesdivexist = document.getElementById("resultscontainer");
			if (doesdivexist) {
				doesdivexist.replaceChildren();
			}
			fetch("/productlist", {
				method: "POST",
				headers: {
					"Content-Type": "application/json",
				},
				body: JSON.stringify(searchvalue),
			})
				.then((res) => res.json())
				.then((productlist) => {
					createProductResults(productlist);
				});
		});
	}
}

export function createProductResults(productlist) {
	console.log(productlist);
	const productElements = document.getElementById("productelements");
	let resultsContainer = document.getElementById("resultscontainer");
	console.log("found resultsContainer?", resultsContainer);
	if (!resultsContainer) {
		resultsContainer = createResultsContainer();
	}

	for (const product of productlist) {
		const id = product.productid;
		const desc = product.productdesc;
		const card = document.createElement("div");
		card.id = "cardtest";
		card.classList.add(
			"opacity-0",
			"transition-all",
			"grid",
			"grid-cols-3",
			"bg-white",
			"p-2",
			"w-full",
			"max-w-[358px]",
			"h-[196px]",
			"scale-95",
			"hover:scale-105",
			"rounded",
			"hover:shadow",
			"ease-in-out"
		);
		card.dataset.productId = id;
		card.dataset.productDesc = desc;
		card.addEventListener(
			"click",
			function () {
				card.innerHTML = "✅";
				card.classList.remove("hover:scale-105", "grid", "grid-cols-3");
				card.classList.add(
					"flex",
					"justify-center",
					"items-center",
					"text-4xl"
				);
				const product = {
					productid: id,
					productdesc: desc,
				};
				fetch("/save-product", {
					method: "POST",
					headers: {
						"Content-Type": "application/json",
					},
					body: JSON.stringify(product),
				});
			},
			{ once: true }
		);

		const image = document.createElement("img");
		image.src = `https://www.kroger.com/product/images/medium/front/${id}`;
		image.alt = desc;
		image.classList.add("rounded-md", "w-full", "h-full", "object-contain");

		const productDescription = document.createElement("p");
		productDescription.id = "description";
		productDescription.classList.add(
			"text-m",
			"mb-2",
			"col-span-2",
			"text-center",
			"m-auto"
		);
		productDescription.textContent = desc;

		const textContainer = document.createElement("div");
		textContainer.classList.add(
			"col-span-2",
			"flex",
			"flex-col",
			"justify-center",
			"font-poppins",
			"m-auto"
		);

		textContainer.appendChild(productDescription);
		card.appendChild(textContainer);
		card.appendChild(image);
		resultsContainer.appendChild(card);
		requestAnimationFrame(() => {
			card.classList.remove("opacity-0");
			card.classList.add("motion-preset-fade", "motion-delay-100");
		});
	}
}

export function createCurrentlyTracked(uniqueStores, productList) {
	let resultsContainer = document.getElementById("resultscontainer");
	if (resultsContainer) {
		resultsContainer.replaceChildren();
	}
	let productElements = document.getElementById("productelements");
	let storeSelector = document.getElementById("storeselector");
	if (!storeSelector) {
		storeSelector = document.createElement("select");
		storeSelector.id = "storeselector";
		storeSelector.classList.add(
			"h-10",
			"p-2",
			"font-poppins",
			"rounded-md",
			"shadow-md",
			"text-sm",
			"pr-8"
		);
		const defaultOption = document.createElement("option");
		defaultOption.textContent = "All stores...";
		defaultOption.selected = true;
		defaultOption.value = "all";
		storeSelector.appendChild(defaultOption);
		for (const store of uniqueStores) {
			const options = document.createElement("option");
			options.value = store.store_id;
			options.textContent = store.address;
			storeSelector.appendChild(options);
		}
		storeSelector.addEventListener("change", (event) => {
			const allCards = document.querySelectorAll("[data-storeid]");
			const selectedValue = event.target.value;
			console.log(selectedValue);
			if (selectedValue === "all") {
				for (const card of allCards) {
					card.classList.remove("hidden");
				}
			} else {
				const hidecards = document.querySelectorAll(
					`[data-storeid]:not([data-storeid="${selectedValue}"])`
				);
				const showcards = document.querySelectorAll(
					`[data-storeid="${selectedValue}"]`
				);
				for (const card of hidecards) {
					card.classList.add("hidden");
				}
				for (const card of showcards) {
					card.classList.remove("hidden");
				}
			}
		});
		const spacer = document.createTextNode(" ");
		productElements.insertBefore(spacer, resultsContainer);
		productElements.insertBefore(storeSelector, resultsContainer);
	}
	for (const product of productList) {
		const productId = product.product_id;
		const desc = product.product_desc;
		const storeId = product.store_id;
		const card = document.createElement("div");
		card.id = "cardtest";
		card.classList.add(
			"opacity-0",
			"transition-all",
			"grid",
			"grid-cols-3",
			"bg-white",
			"p-2",
			"max-w-[358px]",
			"w-full",
			"h-[196px]",
			"scale-95",
			"hover:scale-105",
			"rounded",
			"hover:shadow",
			"ease-in-out"
		);
		card.dataset.productid = productId;
		card.dataset.storeid = storeId;
		card.dataset.productdesc = desc;
		card.addEventListener("click", () => {
			card.innerHTML = "❌";
			card.classList.remove("hover:scale-105", "grid", "grid-cols-3");
			card.classList.add(
				"flex",
				"justify-center",
				"items-center",
				"text-4xl",
				"duration-1000"
			);
			requestAnimationFrame(() => {
				card.classList.remove("opacity-100");
				card.classList.add("opacity-0");
			});
			setTimeout(() => {
				card.remove();
			}, 1000);
			const product = {
				productid: productId,
				storeid: storeId,
			};
			fetch("/delete-product", {
				method: "POST",
				headers: {
					"Content-Type": "application/json",
				},
				body: JSON.stringify(product),
			});
		});
		const image = document.createElement("img");
		image.alt = desc;
		image.src = `https://www.kroger.com/product/images/medium/front/${productId}`;
		image.classList.add(
			"rounded-md",
			"m-auto",
			"w-full",
			"h-full",
			"object-contain"
		);
		const productDescription = document.createElement("p");
		productDescription.id = "description";
		productDescription.classList.add(
			"text-m",
			"mb-2",
			"col-span-2",
			"text-center"
		);
		productDescription.textContent = desc;

		const textContainer = document.createElement("div");
		textContainer.classList.add(
			"col-span-2",
			"flex",
			"flex-col",
			"justify-center",
			"font-poppins"
		);
		textContainer.appendChild(productDescription);
		card.appendChild(textContainer);
		card.appendChild(image);
		resultsContainer.appendChild(card);
		requestAnimationFrame(() => {
			card.classList.remove("opacity-0");
			card.classList.add("opacity-100");
		});
	}
}

function sortCards(storeId) {
	const allCards = document.querySelectorAll("[data-storeid]");
	for (const cards in allCards) {
		if ((cards.dataset.storeid = storeId)) {
			card.style.order = 0;
		} else {
			card.style.order = 1;
		}
	}
}

function searchFilter() {
	document.getElementById("storeselector").value = "all";
	const allCards = document.querySelectorAll("[data-productdesc]");
	const searchResults = document
		.getElementById("productsearch")
		.value.toLowerCase();
	for (const card of allCards) {
		if (card.dataset.productdesc.toLowerCase().includes(searchResults)) {
			card.classList.remove("hidden");
		} else {
			card.classList.add("hidden");
		}
	}
}

function searchNew() {
	const newButton = document.getElementById("productbutton");
	newButton.addEventListener("click", () => {
		const searchvalue = document.getElementById("productsearch").value;
		let doesdivexist = document.getElementById("resultscontainer");
		if (doesdivexist) {
			doesdivexist.replaceChildren();
		}
		fetch("/productlist", {
			method: "POST",
			headers: {
				"Content-Type": "application/json",
			},
			body: JSON.stringify(searchvalue),
		})
			.then((res) => res.json())
			.then((productlist) => {
				createProductResults(productlist);
			});
	});
}
function changeSearchHabit(mode = "product") {
	const oldButton = document.getElementById("productbutton");
	const newButton = oldButton.cloneNode(true);
	document.getElementById("productsearch").value = "";
	oldButton.parentNode.replaceChild(newButton, oldButton);
	if (mode === "product") {
		searchNew();
	} else if (mode === "history") {
		newButton.addEventListener("click", () => {
			searchFilter();
		});
	}
}

function doesResultsExist() {
	let doesdivexist = document.getElementById("resultscontainer");
	if (doesdivexist) {
		return doesdivexist;
	}
	doesdivexist = createResultsContainer();
	return doesdivexist;
}

function getProductElements(mode = "auto") {
	let productElements = document.getElementById("productelements");
	if (productElements) {
		if (mode === "clear") {
			productElements.replaceChildren();
		}
		return productElements;
	} else {
		productElements = document.createElement("div");
		productElements.id = "productelements";
		productElements.classList.add(
			"items-stretch",
			"relative",
			"animate-in",
			"fade-in",
			"slide-in-from-bottom-48",
			"duration-1000"
		);
		if (mode === "auto") {
			const bigDiv = document.getElementById("bigdiv");
			bigDiv.appendChild(productElements);
			return productElements;
		} else if (mode === "manual") {
			return productElements;
		}
	}
}
