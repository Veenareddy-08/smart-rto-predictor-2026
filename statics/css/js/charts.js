const labels = [];
const values = [];

chartData.forEach(item => {

    labels.push(item[0]);
    values.push(item[1]);

});

new Chart(

document.getElementById("riskChart"),

{
    type:"bar",

    data:{

        labels:labels,

        datasets:[{

            label:"Orders",

            data:values

        }]
    },

    options:{
        responsive:true
    }
});