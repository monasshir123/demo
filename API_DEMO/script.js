function getStudent() {

    document.getElementById("result").innerHTML =
        "Loading data...";

    fetch("https://jsonplaceholder.typicode.com/users/2")

    .then(function(response) {
        return response.json();
    })

    .then(function(data) {

        document.getElementById("result").innerHTML =

            "Name: " + data.name + "<br>" +
            "Email: " + data.email + "<br>" +
            "Website: " + data.website + "<br>" +
        
            "City: " + data.address.city;


    })

    .catch(function(error) {

        document.getElementById("result").innerHTML =
            "Data could not be loaded.";

    });

}