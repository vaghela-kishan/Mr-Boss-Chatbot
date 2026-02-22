
// let intents = [];
// let intentsLoaded = false;

// // Load intents from JSON file
// fetch("http://localhost:8000/static/js/intents.json")
//   .then(res => res.json())
//   .then(data => {
//     intents = data.intents;
//     intentsLoaded = true;
//     document.getElementById("user-input").disabled = false;
//     document.getElementById("send-btn").disabled = false;
//   })
//   .catch(err => {
//     console.error("Failed to load intents:", err);
//     alert("Failed to load chatbot data.");
//   });

// function getData() {
//   const userInput = document.getElementById("user-input").value.trim();
//   if (!userInput) return;

//   const chatBody = document.getElementById("chat-body");
  

//   const userDiv = document.createElement("div");
//   userDiv.className = "chat-message user";
//   userDiv.innerText = userInput;
//   chatBody.appendChild(userDiv);
  

//   let reply = "";

//   if (!intentsLoaded) {
//     reply = "Please wait... bot is still loading.";
//   } else {

//     // reply = "Sorry, I didn't understand that.";
//     let matched=false;


//     outerLoop:
//     for (let intent of intents) {
//       reply = "Sorry, I didn't understand that.";
//       for (let pattern of intent.patterns) {
//         if (userInput.toLowerCase().includes(pattern.toLowerCase())) {
//           const responses = intent.responses;
//           reply = responses[Math.floor(Math.random() * responses.length)];
//           matched=true;
//           break outerLoop;
//         }
        
//       }
      
//     }
  
//   const botDiv = document.createElement("div");
//   botDiv.className = "chat-message bot";
//   botDiv.innerText = reply;
  
//   chatBody.appendChild(botDiv);

//   chatBody.scrollTop = chatBody.scrollHeight;
//   document.getElementById("user-input").value = "";
// }
// }

// document.getElementById("user-input").addEventListener("keydown", function(event) {
//   if (event.key === "Enter") {
//     document.getElementById("send-btn").click();
//   }
// });
// function getData() {
//   const userInput = document.getElementById("user-input").value.trim();
//   if (!userInput) return;

//   const chatBody = document.getElementById("chat-body");

//   const userDiv = document.createElement("div");
//   userDiv.className = "chat-message user";
//   userDiv.innerText = userInput;
//   chatBody.appendChild(userDiv);

//   fetch("http://localhost:8000/chatbot/", {
//     method: "POST",
//     headers: {
//       "Content-Type": "application/json",
//     },
//     body: JSON.stringify({ message: userInput }),
//   })
//     .then(res => res.json())
//     .then(data => {
      
//       const botDiv = document.createElement("div");
//       botDiv.className = "chat-message bot";
//       botDiv.innerText = data.response;
//       chatBody.appendChild(botDiv);
//       chatBody.scrollTop = chatBody.scrollHeight;
      
//     })
    
//     .catch(err => {
//       console.error("Error talking to chatbot:", err);
//     });
  
  
//   document.getElementById("user-input").value = "";
//   }
// document.getElementById("user-input").addEventListener("keydown", function(event) {
//   if (event.key === "Enter") {
//     event.preventDefault();  // Stop Enter from adding newline
//     // getData();               // Call the function
//   }
// });