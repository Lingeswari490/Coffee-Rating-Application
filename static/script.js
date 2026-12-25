
const coffeeList = document.getElementById("coffeeList");
const message = document.getElementById("message");

// Load coffee items from server
async function loadCoffees() {
    try {
        const response = await fetch("/items");
        const coffees = await response.json();

        coffeeList.innerHTML = "";

        coffees.forEach((coffee, index) => {
            const card = document.createElement("div");

            card.className = "coffee-card";

            // Highlight the leading coffee
            if (index === 0 && coffee.votes > 0) {
                card.classList.add("leader");
            }

            const details = document.createElement("div");

            const name = document.createElement("h3");
            name.textContent = coffee.name;

            const votes = document.createElement("p");
            votes.textContent = "Votes: " + coffee.votes;

            details.appendChild(name);
            details.appendChild(votes);

            const button = document.createElement("button");
            button.textContent = "Vote";

            button.addEventListener("click", () => {
                voteCoffee(coffee.id);
            });

            card.appendChild(details);
            card.appendChild(button);

            coffeeList.appendChild(card);
        });

    } catch (error) {
        message.textContent = "Unable to load coffee items.";
    }
}

// Send vote to Flask server
async function voteCoffee(id) {
    try {
        const response = await fetch(`/items/${id}/vote`, {
            method: "POST"
        });

        const result = await response.json();

        if (!response.ok) {
            message.textContent = result.error;
            return;
        }

        message.textContent = "Vote added successfully!";

        // Reload counts and sorting from server
        await loadCoffees();

    } catch (error) {
        message.textContent = "Unable to submit vote.";
    }
}

// Display coffees when page opens
loadCoffees();
