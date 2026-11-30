
const BACKEND_URL = "http://127.0.0.1:5000";

let selectedSource = "Classical";

// DOM Elements

const generateButton =
    document.getElementById("generateButton");

const keyLength =
    document.getElementById("keyLength");

const generatedKey =
    document.getElementById("generatedKey");

const randomBits =
    document.getElementById("randomBits");

const entropyValue =
    document.getElementById("entropyValue");

const zerosValue =
    document.getElementById("zerosValue");

const onesValue =
    document.getElementById("onesValue");

const runsValue =
    document.getElementById("runsValue");

const backendStatus =
    document.getElementById("backendStatus");

const sourceStatus =
    document.getElementById("sourceStatus");


// --------------------------------
// CHECK BACKEND STATUS
// --------------------------------

async function checkBackend() {

    try {

        const response =
            await fetch(BACKEND_URL + "/");

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        backendStatus.textContent = "Online";

        backendStatus.className = "status online";

    } catch (error) {

        backendStatus.textContent = "Offline";

        backendStatus.className = "status offline";

    }

}


// --------------------------------
// GENERATE CLASSICAL / QUANTUM KEY
// --------------------------------

async function generateKey() {

    const length = parseInt(keyLength.value);

    // Select backend endpoint

    let endpoint;

    if (selectedSource === "Quantum") {

        endpoint = "/api/quantum-key";

    } else {

        endpoint = "/api/classical-key";

    }

    // Loading state

    generateButton.textContent = "Generating...";

    generateButton.disabled = true;

    try {

        const response = await fetch(
            BACKEND_URL + endpoint,
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    length: length
                })

            }
        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                data.error || "Key generation failed"
            );

        }

        // Display generated key

        generatedKey.textContent = data.key;

        // Display random bits

        randomBits.textContent = data.bits;

        // Display entropy

        entropyValue.textContent =
            data.analysis.shannon_entropy;

        // Display zeros

        zerosValue.textContent =
            data.analysis.frequency.zeros;

        // Display ones

        onesValue.textContent =
            data.analysis.frequency.ones;

        // Display runs

        runsValue.textContent =
            data.analysis.runs;

        // Display source

        sourceStatus.textContent =
            data.source;

        // Backend online

        backendStatus.textContent = "Online";

        backendStatus.className = "status online";

        console.log("Backend response:", data);

    } catch (error) {

        alert(
            "Error connecting to backend: " +
            error.message
        );

        console.error(error);

        backendStatus.textContent = "Offline";

        backendStatus.className = "status offline";

    } finally {

        generateButton.textContent =
            "Generate Secure Key";

        generateButton.disabled = false;

    }

}


// --------------------------------
// RANDOMNESS SOURCE BUTTONS
// --------------------------------

const sourceButtons =
    document.querySelectorAll(".source");

sourceButtons.forEach(button => {

    button.addEventListener("click", () => {

        // Remove active class

        sourceButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        // Activate selected button

        button.classList.add("active");

        // Get source name

        const title =
            button.querySelector("h3")
                .textContent
                .trim();

        selectedSource = title;

        // Update source display

        sourceStatus.textContent = title;

        console.log("Selected source:", selectedSource);

    });

});


// --------------------------------
// GENERATE BUTTON EVENT
// --------------------------------

generateButton.addEventListener(
    "click",
    generateKey
);


// --------------------------------
// RUN WHEN PAGE LOADS
// --------------------------------

checkBackend();
