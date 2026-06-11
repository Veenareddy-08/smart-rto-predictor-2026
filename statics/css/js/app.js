async function checkRisk(){

    const response = await fetch("/predict",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            pincode:
            document.getElementById("pincode").value,

            payment:
            document.getElementById("payment").value,

            orders:
            document.getElementById("orders").value,

            rto:
            document.getElementById("rto").value,

            address:
            document.getElementById("address").value

        })
    });

    const data = await response.json();

    let warnings = "";

    if(data.warnings.length > 0){

        warnings =
        `<h3>Warnings</h3>
         <ul>
         ${data.warnings
           .map(x => `<li>${x}</li>`)
           .join("")}
         </ul>`;
    }

    document.getElementById("result")
    .innerHTML =

    `
    <h2>Risk Score : ${data.score}</h2>

    <h2>${data.level} Risk</h2>

    ${warnings}

    <h3>Recommendations</h3>

    <ul>
    ${data.recommendations
      .map(x => `<li>${x}</li>`)
      .join("")}
    </ul>
    `;
}