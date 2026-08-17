# Exam Score Distribution

## About This Project

I created this project to understand how Python can be used to generate data and visualize it using a histogram.

Since I did not have real exam score data, I used NumPy to generate 1,000 simulated exam scores. I then used Matplotlib to create a histogram and understand how the scores are distributed.

## Tools I Used

* Python
* NumPy
* Pandas
* Matplotlib

## What I Did

### 1. Imported the Libraries

First, I imported NumPy and Matplotlib because I needed them to generate the data and create the graph.

I also imported Pandas, although I did not directly use it in this particular project.

### 2. Generated Exam Scores

I used the following code to generate the scores:

```python
data = np.random.normal(70, 10, 1000)
```

This generated 1,000 random exam scores using a normal distribution.

I used:

* **70** as the average score
* **10** as the standard deviation
* **1,000** as the number of scores

This means that most of the generated scores are expected to be around 70.

### 3. Created the Histogram

Next, I created a histogram to see how the exam scores are distributed.

I divided the data into **17 bins**. Each bar represents the number of scores that fall within a particular score range.

I used a **light green color** for the bars and **orange edges** to make the graph easier to read.

### 4. Added the Mean Line

I added a red dashed vertical line to show the mean of the generated scores.

This helped me easily identify where the center of the distribution is.

### 5. Added Labels

I added a title and labels to make the graph easy to understand.

* **Title:** Exam Score Distribution
* **X-axis:** Score
* **Y-axis:** Frequency

## What I Observed

After running the program, I could see that most of the scores were concentrated around **70**, which is the mean I used while generating the data.

The number of scores decreases as we move farther away from the mean. This gives the graph the shape of a normal distribution.

The exact scores and frequencies can change each time I run the program because the data is randomly generated.

## Graph

![Exam Score Distribution](exam_score_distribution.png)

## What I Learned

Through this project, I learned how to:

* Generate random data using NumPy
* Create a histogram using Matplotlib
* Understand mean and standard deviation
* Read and interpret a frequency distribution
* Add labels, colors, and a mean line to a graph
* Upload and document a Python project on GitHub

## Conclusion

This was a simple project, but it helped me understand how data can be generated, visualized, and interpreted using Python.

The histogram made it easier for me to see how the exam scores are distributed around the average score of 70.

