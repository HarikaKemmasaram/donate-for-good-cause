// Load charity list
async function loadCharities() {
    try {
        const response = await fetch("/charities/");
        const charities = await response.json();

        let container = document.getElementById("charity-list");
        container.innerHTML = "";

        charities.forEach(charity => {
            container.innerHTML += `
                <div class="charity-card">
                    <h3>${charity.name}</h3>
                    <p>${charity.description || "No description available"}</p>
                    <p><strong>Email:</strong> ${charity.email}</p>

                    <a href="/charities/${charity.id}">
                        <button>View Details</button>
                    </a>
                </div>
            `;
        });
    } catch (error) {
        console.log("Error loading charities:", error);
    }
}

// Load donation feed
async function loadFeed() {
    try {
        const response = await fetch("/feed/");
        const feed = await response.json();

        let container = document.getElementById("feed-list");
        container.innerHTML = "";

        feed.forEach(post => {
            const media = post.media_path
                ? `<img src="/${post.media_path}" class="feed-media">`
                : "";

            container.innerHTML += `
                <div class="feed-card">
                    <h3>${post.charity_name}</h3>
                    <p>${post.message || ""}</p>
                    ${media}
                    <small>Posted on: ${post.created_at}</small>
                </div>
            `;
        });
    } catch (error) {
        console.log("Error loading feed:", error);
    }
}

// Run functions on page load
window.onload = () => {
    loadCharities();
    loadFeed();
};
