from django.shortcuts import render
from django.http import HttpResponse
from .forms import UploadCSVForm
from .calculations import calculate_adx
import pandas as pd

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64

computed_df = None

def upload_file(request):
    global computed_df

    if request.method == "POST":
        form = UploadCSVForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES['file']

            df = pd.read_csv(csv_file)
            df.rename(columns={df.columns[0]: 'DateTime'}, inplace=True)
            df = calculate_adx(df)

            computed_df = df

            # Plot
            plt.figure(figsize=(12, 5))
            plt.plot(df['ADX'], label='ADX')
            plt.plot(df['+DI14'], label='+DI')
            plt.plot(df['-DI14'], label='-DI')
            plt.legend()
            plt.title("ADX Indicator")

            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            buf.seek(0)
            image_base64 = base64.b64encode(buf.getvalue()).decode()
            plt.close()

            return render(request, 'results.html', {
                'plot': image_base64
            })

    else:
        form = UploadCSVForm()

    return render(request, 'upload.html', {'form': form})


def download_csv(request):
    global computed_df

    if computed_df is None:
        return HttpResponse("No file processed yet.")

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="adx_output.csv"'
    computed_df.to_csv(response, index=False)

    return response
