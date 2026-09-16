

export async function prev_obras(calves, valores) {

    const config = {
        chart: {
            type: "bar",
            height: 300,
            toolbar: {
            show: false
            }
        },
        plotOptions: {
            bar: {
                horizontal: true
            }
        },
        series: [
            {
                name: "Herramientas",
                data: valores
            }
        ],
        xaxis: {
            categories: calves
        },
        yaxis :{
            labels :{
                style: {
                    colors: ["#F5F7FA"]
                }
            }
        }
    };

    const grafico = new ApexCharts(
        document.querySelector("#barra-progreso"),
        config
    );

    grafico.render();
}