document.addEventListener("DOMContentLoaded", () => {
	const zipinput = document.getElementById("zipcode_input");
	const productinput = document.getElementById("product_entry");
	const zipbutton = document.getElementById("zip_button");
	const zipelements = document.getElementById("zipelements");

	zipinput.addEventListener("input", () => {
		if (zipinput.checkValidity()) {
			zipinput.classList.remove("ring-red-500", "ring-2");
			zipinput.classList.add("ring-1", "ring-green-500");
		} else {
			zipinput.classList.add("ring-2", "ring-red-500");
			productinput.classList.add("hidden");
		}
	});
	zipbutton.addEventListener("click", () => {
		if (zipinput.checkValidity()) {
			const zipresults = document.createElement("div");
			zipresults.id = "zipresults";
			zipresults.classList.add(
				"animate-in",
				"slide-in-from-bottom",
				"fade-in",
				"bg-gray-100",
				"mt-2",
				


			)
			zipresults.classList.remove("h-0", "opacity-0", "mt-5");
			zipresults.classList.add("mt-2", "opacity-100", "flex-col");
			fetch("/location", {
				method: "POST",
				headers: {
					"Content-Type": "application/json",
				},
				body: JSON.stringify(zipinput.value),
			})
				.then((res) => res.json())
				.then((data) => {
					for (const two of data) {
						console.log(two);
						for (const [addr, strnm] of Object.entries(two)) {
							console.log(addr);
							console.log(strnm);
							const li = document.createElement("li");
							li.id = strnm;
							li.textContent = addr;
							li.classList.add(
								"transition-all",
								"duration-300",,
								"m-1",
								"h-0",
								"font-pippins",
								"font-bold",
								"text-sm",
								"animate-in",
								"fade-in"
							);
							zipresults.appendChild(li);
							li.addEventListener("click", () => {
								fetch("/save-store", {
									method: "POST",
									headers: {
										"Content-Type": "application/json",
									},
									body: JSON.stringify({ strnm: addr }),
								});
							});
						}
					}
				});
		}
	});
});
