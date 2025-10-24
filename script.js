function recommendDestination() {
    const type = document.getElementById("vacationType").value;
    const budget = document.getElementById("budget").value;

    let destination = "";

    if(type === "beach") {
        if(budget === "low") destination = "Goa, India";
        else if(budget === "medium") destination = "Bali, Indonesia";
        else destination = "Maldives";
    } 
    else if(type === "mountain") {
        if(budget === "low") destination = "Manali, India";
        else if(budget === "medium") destination = "Swiss Alps";
        else destination = "Banff, Canada";
    } 
    else if(type === "city") {
        if(budget === "low") destination = "Bangkok, Thailand";
        else if(budget === "medium") destination = "Paris, France";
        else destination = "New York, USA";
    } 
    else if(type === "adventure") {
        if(budget === "low") destination = "Rishikesh, India";
        else if(budget === "medium") destination = "Queenstown, New Zealand";
        else destination = "Patagonia, Chile";

    }

    document.getElementById("result").innerText = "Recommended Destination: " + destination;
}
