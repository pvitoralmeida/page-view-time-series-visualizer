import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data
df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date')

# Clean data
df = df[(df['value'] >= df['value'].quantile(0.025)) & 
        (df['value'] <= df['value'].quantile(0.975))]

def draw_line_plot():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.plot(df.index, df['value'], color='red')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')

    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Preparar dados
    df_bar = df.copy()
    df_bar.reset_index(inplace=True)
    df_bar['date'] = pd.to_datetime(df_bar['date'])
    df_bar['year'] = df_bar['date'].dt.year
    df_bar['month'] = df_bar['date'].dt.month

    # Agrupar por ano e mês
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().reset_index()

    # Mapear meses para nomes completos
    month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    df_bar['month_name'] = df_bar['month'].apply(lambda x: month_names[x-1])

    # Garantir ordem correta dos meses
    df_bar['month_name'] = pd.Categorical(df_bar['month_name'], categories=month_names, ordered=True)

    # Criar figura
    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=df_bar,
        x='year',
        y='value',
        hue='month_name',
        palette='tab10',
        hue_order=month_names,
        ax=ax
    )

    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.set_title('Average Daily Page Views for Each Month Grouped by Year')
    ax.legend(title='Months')

    fig.tight_layout()
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['date'] = pd.to_datetime(df_box['date'])
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')  # Abbreviated month names

    # Order month
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    # Draw box plots
    fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(12, 8))

    # Year-wise box plot
    sns.boxplot(data=df_box, x='year', y='value', ax=ax[0])
    ax[0].set_xlabel('Year')
    ax[0].set_ylabel('Page Views')
    ax[0].set_title('Year-wise Box Plot (Trend)')

    # Month-wise box plot
    sns.boxplot(data=df_box, x='month', y='value', ax=ax[1], order=month_order)
    ax[1].set_xlabel('Month')
    ax[1].set_ylabel('Page Views')
    ax[1].set_title('Month-wise Box Plot (Seasonality)')

    fig.tight_layout()
    fig.savefig('box_plot.png')
    return fig
