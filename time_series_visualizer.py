import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import calendar
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()


# Import data and set the date column as the index
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    parse_dates=['date'],
    index_col='date'
)

# Clean data by removing the bottom and top 2.5% of values
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


def draw_line_plot():
    # Copy the original cleaned data
    df_line = df.copy()

    # Create the line chart
    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(
        df_line.index,
        df_line['value'],
        color='red',
        linewidth=1
    )

    # Set the chart title and axis labels
    ax.set_title(
        'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    )
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.tight_layout()

    # Save image and return fig
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    # Copy data for monthly analysis
    df_bar = df.copy()

    # Extract year and month from the date index
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # Calculate average monthly page views for each year
    df_bar = df_bar.groupby(
        ['year', 'month']
    )['value'].mean().unstack()

    # Arrange months in chronological order
    df_bar = df_bar.reindex(columns=range(1, 13))

    # Convert month numbers into full month names
    df_bar.columns = list(calendar.month_name)[1:]

    # Draw the grouped bar chart
    fig, ax = plt.subplots(figsize=(14, 8))

    df_bar.plot(
        kind='bar',
        ax=ax
    )

    # Set axis labels and legend
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    ax.tick_params(axis='x', rotation=90)

    fig.tight_layout()

    # Save image and return fig
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    # Prepare data for box plots
    df_box = df.copy()
    df_box.reset_index(inplace=True)

    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [
        d.strftime('%b') for d in df_box.date
    ]

    # Define the chronological month order
    month_order = [
        'Jan', 'Feb', 'Mar', 'Apr',
        'May', 'Jun', 'Jul', 'Aug',
        'Sep', 'Oct', 'Nov', 'Dec'
    ]

    # Create two adjacent box plots
    fig, axes = plt.subplots(
        1, 2,
        figsize=(16, 6)
    )

    # Draw the yearly box plot
    sns.boxplot(
        data=df_box,
        x='year',
        y='value',
        ax=axes[0]
    )

    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    axes[0].set_yticks(range(0, 200001, 20000))
    axes[0].set_ylim(0, 200000)

    # Draw the monthly box plot
    sns.boxplot(
        data=df_box,
        x='month',
        y='value',
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title(
        'Month-wise Box Plot (Seasonality)'
    )
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.tight_layout()

    # Save image and return fig
    fig.savefig('box_plot.png')
    return fig
