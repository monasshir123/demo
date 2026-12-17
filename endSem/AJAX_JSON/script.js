
function loadStudent1() {

    let xhttp = new XMLHttpRequest();

    xhttp.onload = function() {
        let student = JSON.parse(this.responseText);

        document.getElementById("result1").innerHTML =
            "Name: " + student.name + "<br>" + 
            "Course: " + student.course;
    };

    xhttp.open("GET", "student1.json", true);
    xhttp.send();
}


function loadStudent2() {

    let xhttp = new XMLHttpRequest();

    xhttp.onload = function() {
        let student = JSON.parse(this.responseText);

        document.getElementById("result2").innerHTML =
            "Name: " + student.name;
    };

    xhttp.open("GET", "student2.json", true);
    xhttp.send();
}
