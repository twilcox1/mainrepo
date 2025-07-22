/** @type {import('tailwindcss').Config} */
module.exports = {
	content: ["./static/**/*.js", "./templates/**/*.html"],
	theme: {
		extend: {
			transitionDelay: {
				10: "10ms",
				20: "20ms",
				30: "30ms",
				40: "40ms",
				50: "50ms",
				60: "60ms",
				70: "70ms",
				80: "80ms",
				90: "90ms",
			},
		},
	},
	plugins: [
		require("tailwindcss-motion"),
		require("@tailwindcss/forms"),
		require("@tailwindcss/typography"),
		require("@tailwindcss/container-queries"),
		require("tailwindcss-animate"),
	],
};
