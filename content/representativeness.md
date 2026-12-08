JEL codes: D83, D84, D91, G12, G41\
keywords: interference; base-rate neglect; context; diagnostic expectations; recognition memory

# Introduction

Our memories of past experiences guide not only our thoughts but also our choices. We choose to save when we think about the need for future resources, or when we fear a negative shock to our wealth, and we choose to consume when positive experiences associated with a consumption good come to mind. Whereas economic choice theories have traditionally assumed that rational agents recall the correct probability distributions associated with different states of the world, some economic models contemplate the role of memory in shaping how we construct these distributions from our record of past experiences (Bordalo et al. 2018, 2019, 2020; Nagel and Xu 2022; Mullainathan 2002; Wachter and Kahana 2024).

Rather than rational expectations, the study of human memory takes as its starting point the fundamental forces of recency, similarity, and temporal contiguity. Yet for many years economics and psychology shared a consensus: if a pair of words, concepts, or objects frequently occur together, they will form an association, and the more they co-occur the stronger that association will be. Memory should enable agents to learn about reality, which means accurately learning conditional probability distributions. Estes ((1972), (1976)) emphasized the ability of memory theories to reproduce Bayesian findings. Among the first to question this consensus was Kahneman and Tversky ((1972), (1973)) and (Tversky and Kahneman 1973), who showed, in a series of experiments, that agents do not follow Bayesian updating. These subjects ignore crucial information, such as the base rate, in favor of other information that, to the Bayesian, is irrelevant. Drawing an analogy to basic perception, their theory was that human cognition relied on "heuristics" that were efficient but could be badly misleading (Tversky and Kahneman 1974).

Chief among these was the representativeness heuristic. This heuristic is best explained with a more modern example. (Bordalo et al. 2021) show that subjects who see more blue numbers than orange numbers will "forget" the blue numbers if they see other blue objects. Those other blue objects are irrelevant, and yet, to the agent, they are decisive.

We explain the representativeness heuristic with a cognitive theory. Our work builds on the retrieved context theory of (Howard and Kahana 2002), as adapted to recognition memory by (Jin et al. 2024), and thus follows the basic principles of associative memory and contextual retrieval. Our model treats probabilistic judgment as a flash of recognition. Think of recognition as a handshake between a cue and a target. The subject or agent determines, based on the cue, whether the cue and target go together. This determination is not based on the frequency with which they are observed together but whether they were observed under the same context. In other words, it is the similarity of the retrieved contexts that determines the recognition of an association between two objects.

We then show our model quantitatively fits the experimental findings on representativeness. To test our model's predictions, we then produce representativeness in an associative recognition task in a novel laboratory setting on name--face associations: recognition of a studied pair declines as the name is paired with more faces. Finally, we show how our theory can explain additional findings, such as the conjunction fallacy, and how it can account for financial market anomalies such as excess volatility, the value premium, negative stub values, and the demand for safe assets.

A large literature on representativeness has followed Kahneman and Tversky's introduction of the term (see Benjamin 2019, for a survey). One strand of the literature takes the heuristic as given and examines its properties and implications. Its importance for behavioral finance was recognized by Barberis et al. (1998). (Bordalo et al. 2016) take the qualitative theory of Kahneman and Tversky and operationalize it for use in economics. This work motivated an influential framework known as diagnostic expectations (Bordalo et al. 2018). Under diagnostic expectations, the hypotheses are future states and the data are current news: the agent overweights the states that the news has made more likely, relative to what would have been expected without the news. The framework has been applied to a wide range of phenomena such as the cross-section of stock returns (Bordalo et al. 2019), financial crises (Gennaioli and Shleifer 2018), and why aggregate real investment rates vary over time (Bordalo, Gennaioli, et al. 2026).

A second strand of the literature focuses on the cognitive origins of the heuristic. (Bhatia 2017) traces the representativeness heuristic back to information that emerges in language based on common usage. He uses word-embedding models to construct a vector representation for each word in various representativeness experiments. He then shows that similarity-based judgments match the proximity of the words to each other in a high-dimensional vector space. Frequency of word usage, as captured by the word-embedding model, determines the location of the words and their proximity. This work shows that representativeness can be understood as a subset of a broader similarity-based calculation that informs judgment. The disadvantage of this approach is that it does not describe how such common usage is formed, and thus it cannot be used in novel situations where researchers already control for prior language-based similarities, as in (Bordalo et al. 2021). Our model also uses a similarity-based judgment, but the similarity arises from the agent or subject's internal context. (Gennaioli and Shleifer 2010) relate representativeness to selective recall: the examples that first come to mind are those that best predict each hypothesis. They assume this rule of recall, in the spirit of Kahneman and Tversky, and do not provide an account based on models of memory. MINERVA-DM (Dougherty et al. 1999) and the model of (Bordalo et al. 2023) are, like ours, models of memory. We discuss them in detail in Section 5, where we contrast the sampling theory of Bordalo et al. (2023) with our recognition-based approach. Their model assumes that the agent makes the same number of draws from memory for each hypothesis, an assumption that is crucial to its account of representativeness.

As the previous paragraph demonstrates, the fields of psychology and economics have sought an origin for the representativeness heuristic, and moreover conjectured that that origin lay in the study of human memory. While Kahneman and Tversky viewed a heuristic itself as a cognitive theory, there are serious problems with this approach. For instance, heuristics cannot be applied in a first-principles way across domains in the manner of rational expectations (Benjamin 2019), and they do not have clear boundaries of when they apply and when they do not (Gigerenzer 1996). For this reason, heuristics sit uneasily alongside other concepts in behavioral economics. By providing an underlying theory we take the heuristic, which is a statement about probability judgment, and extend it: to the conjunction fallacy (Tversky and Kahneman 1983) and to the overestimation of a category among heterogeneous words (Bordalo et al. 2023), and, outside its domain, to the fan effect of (Anderson 1974) and, more speculatively, to applications in finance such as excess volatility, the value premium, stub values (Lamont and Thaler 2003) and the demand for safe assets. We also relate it to, and put it on an equal footing with, established forces within the study of human memory.

The remainder of the paper is organized as follows. Section 2 gives a formal definition of the heuristic and connects our definition with related concepts in the literature. Section 3 describes a cognitive model of the representativeness heuristic. Section 4 applies the model to five experiments: the Tom W. experiment of (Kahneman and Tversky 1973), the abstract images of (Bordalo et al. 2021), the conjunction fallacy of (Tversky and Kahneman 1983), a new name--face experiment that brings representativeness into a paired-associates task, and the lists of words of (Bordalo et al. 2023). Section 5 describes why we use associative recognition to explain the representativeness heuristic, and how our approach compares with existing ones. Section 6 develops a series of applications to financial markets, including negative stub values in equity carve-outs, the demand for safe assets, the value premium, and excess volatility. Section 7 concludes.

# Defining the representativeness heuristic 

According to (Kahneman and Tversky 1972), "A person who follows \[the representativeness\] heuristic evaluates the probability of an uncertain event, or a sample, by the degree to which it is: (i) similar in essential properties to its parent population; and (ii) reflects the salient features of the process by which it is generated." Perhaps recognizing the limitations of this definition, the authors also note that representativeness is "easier to assess than to characterize." The experiments in the 1972 paper highlight misperceptions of randomness and that subjects struggle to compute posterior probabilities from sample proportions. These experiments convincingly showed that subjects depart from Bayesian reasoning, in part because they made use of settings where the Bayesian outcome was clear. However, the settings were contrived, and clearly differed from those in which people make decisions relevant to their lives using knowledge obtained from experience.

It was later, in their (1983) study, that Tversky and Kahneman wrote that what makes a hypothesis $h$ representative of data $d$ is both the co-occurrence of $h$ and $d$, and the lack of co-occurrence of $h$ and alternative data $-d$. The latter is fundamentally non-Bayesian. In the meantime, in (1973), the authors put forward the experiment that elucidated the concept of representativeness as it is now understood.

**Experiment 1** ((Kahneman and Tversky 1973)). *Subjects are given a brief description of an intelligent, organized, and introverted student and are asked to rank several fields of graduate study in order of likelihood. The subjects tend to state that the student is more likely to study computer science than the humanities, even though there are many more students in the humanities than in computer science.*

A more recent experiment provides another example of representativeness:

**Experiment 2** ((Bordalo et al. 2021)). *Study subjects view a sequence of images: 10 orange numbers, 15 blue numbers, and 25 blue words. When asked the likely color of an object, given that it is a number, 52% of subjects say orange is the likely color.*

Crucially, both examples draw on subjects' experience of events. In the prior example, answers from a base-rate group of study subjects, asked to estimate the base rates of academic subjects in nine fields, proxy for that experience. In the second, the experiment itself produces the experience. In neither case are the results reflective of an inability to solve a math problem, but rather capture something about everyday life.

In both cases, subjects' mistaken assessments have a *kernel of truth* (Bordalo et al. 2016). Computer science students are more likely to be introverted than the general population. In the (Bordalo et al. 2021) experiment, if an item is orange, it must be a number. However, inference by study subjects goes further, to the incorrect conclusion that introverted students are more likely to study computer science, ignoring the base rate of computer science students in the population (as of the 1970s) and concluding that numbers are more likely to be orange, ignoring the base rate of blue images. However, while subjects report incorrect probabilities, their inference does not seem *that* irrational --- we can see ourselves making a similar mistake. One senses that these examples are getting at a specific cognitive deficit to which humans are subject, analogous to an optical illusion.

To formalize these notions, define the set $\Omega$ to be the population of interest. Each element of $\Omega$ consists of a pair of features (for example, being a number and being blue, or being an introvert and being a salesman). In the two experiments above, one of the elements of the pair forms the cue. Following (Bordalo et al. 2021), we refer to the set of possible cues as $D = \{d_1, \ldots, d_K\}$. By analogy with Bayesian updating, the cue forms the "data" on which the agent conditions. The other element of the pair is subject to retrieval based on the cue. Again following Bordalo et al. (2021), we refer to this as the *hypothesis* and denote the set of possible hypotheses by $H = \{h_1, \ldots, h_J\}$. Let $P$ be the physical probability measure over $\Omega = H\times
D$.

The experiment or survey asks questions pertaining to probabilities. Our theory is that subjects' answers need not reflect a probability measure in the traditional sense. The psychological theory implicit in many models of economic decision-making is that an agent carries a probability measure in their head and updates it in a manner that either approximates the laws of probability or departs from these laws in defined ways. Our view is different: the agent responds to cues, and it is the associations the agent carries in their head and updates. The laws of associations, not the mathematical laws of probability, govern the updating process. Nonetheless, it is convenient to use the notation $\Phat$ to denote elicited probabilities, keeping in mind that $\Phat$ need not have the properties of a probability measure.

We now formulate a general statement of the kernel of truth and the representativeness heuristic. Our definitions are based on those of (Bordalo et al. 2016).

**Definition 1**. *Given a physical probability measure $P$,the hypothesis-data pair $(h,d)$ exhibits the *kernel of truth* if $$
P(h|d)>P(h),
\tag{1}
$$ or equivalently $$
P(h|d)>P(h|{-d}),
\tag{2}
$$ where $-d$ represents $D\setminus\{d\}$, the elements of $D$ that are not equal to $d$.[^6]*

(Bordalo et al. 2016) refer to the ratio $P(h|d)/P(h|{-d})$ as the *representativeness of data $d$ for hypothesis $h$*.

**Definition 2**. *Elicited probabilities $\Phat$ for the hypothesis-data pair $(h,d)$ exhibit the *representativeness heuristic* if $(h,d)$ exhibits the kernel of truth, and if $$
\Phat(h|d)>\Phat({-h}|d).
\tag{3}
$$*

A heuristic is a judgment strategy that need not always lead to error. The definition above captures the representativeness heuristic. A bias occurs when (3) is said to be true, but, nonetheless, $$
P(h|d)\leq P({-h}|d).
\tag{4}
$$ An observation $d$ increases the probability of $h$ (condition (1)), but need not imply that $h$ is more probable than the alternative $-h$.

The puzzle can be stated in both probabilistic and cognitive terms. Probabilistically, to rank hypotheses by their posterior probability given $d$ is to rank them by the joint occurrence of $h$ and $d$; what happens when $-d$ occurs is irrelevant. In cognitive terms, a memory system that stores joint occurrences of events should retrieve the hypothesis most frequently paired with the cue. If $d$ co-occurs more often with $-h$ than with $h$, then cueing on $d$ should preferentially retrieve $-h$ rather than $h$; the strength of the $d$ and $-h$ "handshake" ought to exceed that of $d$ and $h$. Yet the data show this is not what happens: irrelevant memories associated with $-d$ contaminate the connection between $d$ and $-h$. In Experiment 1, the cue $d$ is the statement that Tom is "intelligent, organized, and introverted." Hypothesis $h$ is that he majors in computer science; hypothesis $-h$ is that he majors in the humanities. In Experiment 2, 'Number' forms the cue. The hypotheses are orange and blue.

(Kahneman and Tversky 1972) appeal to "representativeness" and "availability": $h$ is (mistakenly) judged more probable than $-h$ because $h$ is representative of $d$. But why should $h$, and not $-h$, be representative of $d$? Why should $h$ be more available than $-h$? (Bordalo et al. 2016) noted that the key missing ingredient in the literature is the explicit role of $P(h|{-d})$, which has no normative role in Bayesian inference.

<figure id="fig:conditions" data-latex-placement="h!">

<figcaption>Conditions likely to produce the representativeness heuristic. The agent observes many pairs <span class="math inline">(−<em>h</em>, <em>d</em>)</span>, represented by the dark line, and fewer pairs <span class="math inline">(<em>h</em>, <em>d</em>)</span>. Observations of <span class="math inline">−<em>h</em></span> also frequently co-occur with <span class="math inline">−<em>d</em></span>, but observations of <span class="math inline"><em>h</em></span> do not.</figcaption>
</figure>

# A cognitive theory of the representativeness heuristic 

Here, we offer a cognitive theory of the representativeness heuristic. Our theory is based on *associative recognition*, one of the main experimental paradigms in the literature on human memory (Murdock 1965; Murdock and Hockley 1989; Hockley 1992; Osth and Fox 2019; Osth and Dennis 2024).

In the associative recognition task, the subjects memorize a list of pairs. Subjects are then presented with a pair and asked if the pair was on the list. The test mixes studied pairs with pairs rearranged from other studied pairs (lures): after studying A--B and C--D, a subject may be tested on A--B or on A--D. The term associative recognition arises from the need for subjects to recognize the association between one member of the pair and the other. The set of pairs presented to subjects is known as *paired associates*. Paired associates are used not only in associative recognition, but also in cued recall, in which one item of the pair cues the subject to try to recall the second item. Note that cued recall, like free recall, requires production.

At first glance, there may seem to be little relation between associative recognition and representativeness. The experiments described in Section 2 require a probabilistic judgment, not recognition of whether two items form a pair. However, we argue that this difference is merely superficial. At a deeper level, probabilistic judgment as measured by these tasks is a matter of answering the question: do two traits belong together or not? These tasks present subjects, directly or implicitly, with conjunctions of features and ask how well these conjunctions match the information in memory. In the section below we describe our model of associative memory and how it makes predictions about the outcome of these experiments.

## Model 

We start with the (Wachter and Kahana 2024) model of associations, which is ultimately based on the temporal context model of (Howard and Kahana 2002). The Howard and Kahana (2002) model accounts for data from the *free recall* task. In free recall, subjects learn a list of words and then remember the words in any order. Free recall has proven to be a highly useful paradigm in memory theory because it sheds light on how people transition from one thought to another. The literature on human learning and memory highlights three major principles: similarity, recency, and temporal contiguity. Similarity refers to the priority accorded to information that is similar to the presently active features, recency refers to priority given to recently experienced features, and temporal contiguity refers to the priority given to items experienced close in time to a just-remembered item. These principles determine what information get priority in memory. Free recall isolates temporal contiguity: subjects are more likely to recall next an item that occurred close in time to the item just recalled. Temporal contiguity, originally conjectured by Aristotle, has broad and deep empirical support.[^7]

(Wachter and Kahana 2024) model lifetime portfolio decisions. According to this model, the agent simulates future states by freely recalling prior experiences, with weights determined by present context and by the associations between features and context. In contrast, the probabilistic judgment task that is the focus of this paper is best thought of as *recognition*. Recognition and recall are distinct: recall requires production on the part of the subject; recognition does not. Recently, (Jin et al. 2024) adapt the (Howard and Kahana 2002) model to recognition memory, and show how it can explain a range of experimental phenomena. We combine elements of Jin et al. (2024) with Wachter and Kahana (2024).

As in (Wachter and Kahana 2024), the central object is the *memory matrix* $M$, a matrix of fixed dimension whose rows correspond to context states and whose columns correspond to features. The agent's cognitive architecture determines the dimensions of $M$. In the examples below, we consider a submatrix of $M$, and the corresponding subvector of features and context.

Objects typically present multiple features: a single image is both blue and a number. We represent such an object directly as a *composite representation* (Metcalfe 1991): a vector of zeros and ones in a feature space of very large dimension, equal to one in the place of each feature that the object presents and to zero elsewhere. A *single feature*, such as 'Blue' or 'Number,' is the vector with a one in its own place alone. Distinct features occupy distinct places and are therefore orthogonal by construction. The features in our examples are categories: the image of a '5' presents the feature 'Number,' which it shares with every other number, along with features of its own. We take these categories as given. A complete account would require a theory of how subjects group features into categories. Appendix B develops the retrieved-context interpretation of the composite representation: features are not taken in all at once but processed over a period of time, and an unchanging context binds them into the composite.

Agents view feature vectors $f_i$ together with a temporal context $x_i$, an internal mental state that evolves through time. Each experience adds an outer product to the memory matrix: $$\begin{eqnarray}
 M_n & \equiv & M_{n-1} + x_n f_{n}^\top \tag{5}
 \\
& = & M_0 + \sum^n_{i = 1} x_i f_i^\top, \tag{6}
\end{eqnarray}$$ where $M_0$ consists of initial associations. Context, through the memory matrix, governs what comes to mind. Say that the environment presents the agent with features $f_{\textsc{ Cue}}$. These features cue context $\boldsymbol{x}_{\textsc{ Cue}}$: $$
\boldsymbol{x}_{\textsc{ Cue}}\propto M_n f_{\textsc{ Cue}},
\tag{7}
$$ where context is determined up to a scalar multiple. Substituting (7) into (6) yields the following: $$
\boldsymbol{x}_{\textsc{ Cue}}\propto M_0f_{\textsc{ Cue}}+ \sum^n_{i = 1} x_i (f_i^\top f_{\textsc{ Cue}}).
\tag{8}
$$ Equation 8 shows that features evoke the past contexts under which they are experienced. A context $x$ appears in the sum in (8) if the corresponding $f_i$ has a positive inner product with the current feature; otherwise it does not. Thus, retrieved context is a weighted average of past contexts associated with the current feature. This basic contextual retrieval enabled the jump back in time that drove decision making in (Wachter and Kahana 2024), and it will drive probabilistic assessments in this paper.

We assume that items viewed at different times are viewed under orthogonal contexts: $$
 x_{i + 1} \in \{x_1,\ldots,x_i\}^\perp,
\tag{9}
$$ where $\{x_1,\ldots,x_i\}^\perp$ denotes the set of vectors orthogonal to previous contexts. This assumption on contextual evolution significantly simplifies our analysis. It lacks a contextual link between pairs. If our purpose was to advance the modeling of human memory, we would retain this link at the cost of a much more complicated model. The effect of inter-pair temporal contiguity, however, is unlikely to be first-order when accounting for representativeness, which is our focus.

In the (Jin et al. 2024) extension of the (Howard and Kahana 2002) model, whether recognition occurs or not depends on *contextual similarity*. The cue $f_{\textsc{ Cue}}$ retrieves context $\boldsymbol{x}_{\textsc{ Cue}}$, (7). To recognize an association, the agent considers the context retrieved by target feature $f_{\textsc{ Target}}$: $$\boldsymbol{x}_{\textsc{ Target}}\propto Mf_{\textsc{ Target}}$$ (suppressing the subscript $n$). The agent compares these retrieved contexts based on their inner products to some threshold criterion $c_{\rm recog}\in (0,1)$: $$
\boldsymbol{x}_{\textsc{ Cue}}\cdot \boldsymbol{x}_{\textsc{ Target}}> c_{\rm recog}.
\tag{10}
$$ If the inner product exceeds the threshold, the cue and target are recognized as a pair. If there are two targets, as is the case with the representativeness heuristic, the one with the higher inner product is the one the agent chooses as the match. Retrieved contexts are scaled so as to be norm 1 according to the standard Euclidean ($L^2$) norm, implying that the inner product is equivalent to cosine similarity (we discuss the choice of norm below). In Section 4.2.3, we generalize the model to allow an error term to combine with (10) to determine recognition. We now summarize the model.

**Model Summary 1**. *Suppose an agent views $n$ experiences as feature vectors $f_i,$ $i =
1,\ldots, n$. Feature vectors $f_i$ combine with orthogonal contexts $x_i$ to form memory $M$ as in (6). Let $f_d$ represent a cue and let $f_h$ and $f_{-h}$ represent targets. When cued with $d$, the agent recognizes target $h$ as more likely than some other target $-h$ if $$\boldsymbol{x}_{h}\cdot \boldsymbol{x}_d > \boldsymbol{x}_{-h} \cdot \boldsymbol{x}_d$$ where $\boldsymbol{x}_\mathcal{j},$ $\mathcal{j}\in \{h, {-h}, d\}$, is a norm-1 retrieved context vector such that $\boldsymbol{x}_{\mathcal{j}} \propto M
f_{\mathcal{j}}$.*

To understand how this model accounts for the representativeness heuristic, consider the following simplified version of Experiment 2. There is a list of three elements: a blue number 5, an orange number 3, and a blue word 'CAT.' Each becomes embedded in its own context, as a vector of zeros and ones over the features 'Number,' 'Word,' 'Blue,' and 'Orange.' Because the contexts are orthogonal, we take them to be coordinate directions of the context space, so that each memory fills a row of $M$. We abstract away from pre-experimental associations by setting all elements of $M_0$ to zero.[^8] Then, suppressing subscripts, $$
M = \begin{blockarray}{rccccc}
 & \textsc{ Number}& \textsc{ Word}& \textsc{ Blue}& \textsc{ Orange}& \cdots \\
\begin{block}{r[ccccc]}
 blue `5' & 1 & 0 & 1 & 0 & \cdots \\
 orange `3' & 1 & 0 & 0 & 1 & \cdots \\
 blue `CAT' & 0 & 1 & 1 & 0 & \cdots \\
 (no experience yet) & 0 & 0 & 0 & 0 & \cdots \\
 & \vdots & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}
\tag{11}
$$ The cue is the feature 'Number,' which retrieves context $$
\boldsymbol{x}_{\textsc{ Number}}\equiv \frac{Mf_{\textsc{ Number}}}{||Mf_{\textsc{ Number}}||} \propto \myvectoriii{1}{1}{0} \propto
\myvectoriii{1/\sqrt{2}}{1/\sqrt{2}}{0}.
\tag{12}
$$ This is the first column of $M$, scaled so as to be norm 1. We show the entries of each retrieved context for the three contexts of the list. Targets are 'Blue' and 'Orange': $$
\boldsymbol{x}_{\textsc{ Blue}}\equiv \frac{Mf_{\textsc{ Blue}}}{||Mf_{\textsc{ Blue}}||} \propto \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
\propto \begin{bmatrix} 1/\sqrt{2} \\ 0 \\ 1/\sqrt{2} \end{bmatrix}
$$ and $$
\boldsymbol{x}_{\textsc{ Orange}}\equiv \frac{Mf_{\textsc{ Orange}}}{||Mf_{\textsc{ Orange}}||} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} .
$$ Note how $$\begin{array}{ccc}
 \boldsymbol{x}_{\textsc{ Number}}\cdot \boldsymbol{x}_{\textsc{ Orange}}& > & \boldsymbol{x}_{\textsc{ Number}}\cdot \boldsymbol{x}_{\textsc{ Blue}}\\
 \mathrel{$=$}& & \mathrel{$=$}\\
 1/\sqrt{2} & & 1/2
 \end{array}$$ Because the context of 'Number' more closely resembles that of 'Orange,' the subject reports 'Orange' as the more likely color. The presence of the blue words, in effect, drives out the memory of the blue numbers. In each case, the inner product is the number of contexts that the two features share, divided by the square root of the product of the numbers that each retrieves.

Before stating general properties of the model, we develop intuition with two additional examples. First, we consider a list that adds one more blue number. The new memory fills the fourth row of $M$, with a one in the places of 'Number' and 'Blue,' and nothing else in $M$ changes: $$M = \begin{blockarray}{rccccc}
 & \textsc{ Number}& \textsc{ Word}& \textsc{ Blue}& \textsc{ Orange}& \cdots \\
\begin{block}{r[ccccc]}
 blue `5' & 1 & 0 & 1 & 0 & \cdots \\
 orange `3' & 1 & 0 & 0 & 1 & \cdots \\
 blue `CAT' & 0 & 1 & 1 & 0 & \cdots \\
 blue `7' & 1 & 0 & 1 & 0 & \cdots \\
 & \vdots & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}$$ 'Number' and 'Blue' now each retrieve three contexts, two of which they share; 'Orange' retrieves one, which it shares with 'Number.' We see that $$\begin{array}{ccc}
 \boldsymbol{x}_{\textsc{ Number}}\cdot \boldsymbol{x}_{\textsc{ Blue}}& >& \boldsymbol{x}_{\textsc{ Number}}\cdot \boldsymbol{x}_{\textsc{ Orange}}\\
 \mathrel{$=$}& & \mathrel{$=$}\\
 2/3 & & 1/\sqrt{3}
\end{array}$$ This example suggests that inner products have the reasonable property that, as instances of a pair increase, the likelihood of recognition, as measured by the inner product, also increases.

Second, we replace the blue words with gray shapes. In the (Bordalo et al. 2021) experiment, the effect disappears. A simple calculation explains why. Return to the list of three elements. The third memory now has a one in the places of 'Shape' and 'Gray,' and shares no feature with the numbers. 'Number' again forms the cue, and retrieves the first two contexts. The targets are each of the two possible colors. 'Blue' retrieves the first context alone and 'Orange' the second alone, so that $\boldsymbol{x}_{\textsc{ Number}}\cdot\boldsymbol{x}_{\textsc{ Blue}}= \boldsymbol{x}_{\textsc{ Number}}\cdot\boldsymbol{x}_{\textsc{ Orange}}= 1/\sqrt{2}$. The inner product with the context vector $\boldsymbol{x}_{\textsc{ Number}}$ now gives the correct ranking --- namely, equal likelihood for blue and orange.

Retrieved context theory, combined with the tools of recognition memory, offers an entirely novel hypothesis. Likelihoods arise from associative strengths in memories retrieved in response to a cue. The agent looks directly at the similarity to the latent context evoked by the cue. Probabilities do not emerge from the process of recall, but rather from a flash of recognition.

## Properties 

We now formally prove the properties suggested by the simple examples above.

**Theorem 1**. *Suppose that the agent views an unbiased sample of $n$ elements of $H\times D$, each as the composite representation $$
f_i = f_h + f_d, \quad h\in H, d\in D,
\tag{15}
$$ and that $M_0$ is the zero matrix. Assuming the cognitive process described in the Model Summary, with the cue $d\in D$ and the targets $h\in H$ single features, the agent ranks the relative probability of targets $h$ given cue $d$ according to: $$\begin{eqnarray}
 \boldsymbol{x}_h\cdot \boldsymbol{x}_d & = & \frac{P(h,d)}{\sqrt{P(h)P(d)}} \tag{16} \\
 & \propto & \frac{P(h,d)}{\sqrt{P(h,d) + P(h,-d)}}. \tag{17}
\end{eqnarray}$$ Thus, for elements $h,{-h}\in H$, inner products satisfy $$
\boldsymbol{x}_{h}\cdot \boldsymbol{x}_d > \boldsymbol{x}_{-h}\cdot
\boldsymbol{x}_d
\tag{18}
$$ if and only if $$
 P(h|d) >P(-h|d) \sqrt{\frac{P(h)}{P(-h)}}.
 \tag{19}
$$ In the case where $H = \{h, {-h}\}$, namely $H$ consists of only two elements, inner products satisfy (18) if and only if $$
 P(h|d) >P({-h}|d) \sqrt{\frac{P(h)}{1-P(h)}}.
 \tag{20}
$$*

*Proof.* See Appendix A. ◻

Theorem 1 has a geometric interpretation. Because context vectors are unit 1, the inner product is the cosine of the angle between the vectors. If the vectors lie on top of each other, this corresponds to the case in which $\mathcal{j}$ and $\mathcal{k}$ are always seen together. When they are never seen together, the vectors are orthogonal, and everything else lies somewhere in between. See, for example, Figure 2. In panel (a), the context vectors are orthogonal and therefore have zero cosine similarity. In panel (b), the similarity of the contexts is captured by the fact that the angle between them is smaller, implying a higher cosine similarity.

<figure id="fig:angles" data-latex-placement="htbp">
<figure>

<figcaption>Orthogonal contexts</figcaption>
</figure>
<figure>

<figcaption>Associated contexts</figcaption>
</figure>
<figcaption>Geometric interpretation of cosine similarity between context vectors.</figcaption>
</figure>

An immediate consequence of this theorem is how likelihood judgments depend on the probability distribution viewed by the agent. We first ask what happens when, conditional on $d$, $h$ becomes more likely, holding fixed the distribution of $d$ and the conditional probability of $h$ given $-d$, where $-d$ should be understood as any element of $D$ not equal to $d$.

The first statement below says that if $h$ is judged to be more likely than $-h$, and more evidence accumulates in favor of $h$ in the sense that $P(h|d)$ rises, then $h$ will be judged as still more likely than $-h$ when cued by $d$. This is in line with Bayesian reasoning. The second statement says that if $h$ is considered more likely than $-h$, and evidence accumulates that reduces the probability of $h$ conditional on $-d$, then $h$ will be considered as still more likely than $-h$ when cued by $d$. This is contrary to Bayesian reasoning.[^9]

**Theorem 2**. *Suppose that pairs of features are observed in proportion to probabilities $P(\cdot)$, resulting in $\boldsymbol{x}_{h}\cdot \boldsymbol{x}_d>\boldsymbol{x}_{-h}\cdot
 \boldsymbol{x}_d$ for some $h,{-h}\in H$. Assume a new set of feature pairs are observed, updating probabilities to $P'(\cdot)$ such that*

1. *$P'(h|d)>P(h|d)$ but with $P(d)$ and $P(\cdot|{-d})$ unchanged, and with $P({-h}|d)$ either falling or remaining the same; or*

2. *$P'(h|{-d})<P(h|{-d})$ but with $P(d)$ and $P(\cdot|{d})$ unchanged, and with $P({-h}|{-d})$ either increasing or remaining the same.*

*Then, if $\boldsymbol{x}'$ represents the new retrieved context: $$
\boldsymbol{x}_h'\cdot \boldsymbol{x}_d' >\boldsymbol{x}_h\cdot
\boldsymbol{x}_d>\boldsymbol{x}_{-h}\cdot
\boldsymbol{x}_d\geq\boldsymbol{x}'_{-h}\cdot \boldsymbol{x}'_d
\tag{21}
$$*

*Proof.* See Appendix A. ◻

We can also show that, given sufficient evidence of $h$ conditional on $d$, the agent will rank the likelihood of $h$ above any alternatives when cued with $d$. This is consistent with Bayesian reasoning.

**Theorem 3**. *Keeping $P(d)$ and $P(h|{-d})$ fixed, for $P(h|d)$ sufficiently close to 1, $\boldsymbol{x}_{h}\cdot \boldsymbol{x}_d>\boldsymbol{x}_{-h}\cdot
 \boldsymbol{x}_d$.*

*Proof.* See Appendix A. ◻

However, if $h$ becomes sufficiently associated with $-d$, then the agent will rank $h$ below any of the alternatives, inconsistent with Bayesian reasoning.

**Theorem 4**. *Keeping $P(\cdot|d)$ fixed (with $P({-h}|d)>0$), for $P(h)$ sufficiently close to 1, $\boldsymbol{x}_{h}\cdot \boldsymbol{x}_d<\boldsymbol{x}_{-h}\cdot
 \boldsymbol{x}_d$.*

*Proof.* See Appendix A. ◻

For example, consider Experiment 2. $P(\textsc{ Orange})n$ is the count of orange items in the list, and $P(\textsc{ Orange},\textsc{ Number})n$ is the count of orange numbers. Feature $\textsc{ Orange}$ will retrieve a context vector with $P(\textsc{ Orange})n$ nonzero elements. Because the context vector must have norm 1, each of these elements equals $1/\sqrt{P(\textsc{ Orange})n}$. Analogous results hold true for feature $\textsc{ Number}$. Now consider the inner product of these two context vectors. The inner product sums the nonzero elements, of which there are at most $\min(P(\textsc{ Number}),P(\textsc{ Orange}))n$. In this example, there are exactly $P(\textsc{ Orange})n$ nonzero elements, not only because there are fewer orange items, but because all orange items are numbers. If there were some orange items that were not numbers, the context overlap would be less than perfect, and there would be fewer than $P(\textsc{ Orange})n$ nonzero elements. Regardless, the number of nonzero elements scales with $n$. Thus, the inner product does not depend on $n$. In the specific case of orange numbers, the inner product equals $P(\textsc{ Orange},\textsc{ Number})/\sqrt{P(\textsc{ Number})P(\textsc{ Orange})}$, where $P(\textsc{ Orange},\textsc{ Number})$ is the joint likelihood of orange and number.

The discussion in this section highlights the importance of using $L^2$ scaling, namely, the standard Euclidean norm. If we were to use $L^1$ scaling, the inner product would actually fall with the sample size, a counterintuitive result. Each of the elements in the context vector associated with feature $\textsc{ Orange}$ would equal $1/(P(\textsc{ Orange})n)$, whereas each item in the context vector associated with $\textsc{ Number}$ equals $1/(P(\textsc{ Number})n)$. The inner product would equal $P(\textsc{ Number},\textsc{ Orange})/(nP(\textsc{ Number})P(\textsc{ Orange}))$, a decreasing function of $n$. More generally, if both retrieved contexts are scaled under the $L^p$ norm, the inner product is proportional to $n^{1-2/p}$, and it is independent of the sample size only for $p=2$. While one could redefine cognitive processes through cosine similarity (namely, use not the inner product but the scaled inner product), and thus recover the same result under context vectors scaled under the $L^1$ norm, such an approach introduces an extra step without adding explanatory power.

## Questions regarding probability and number 

We focus on what the model implies for the relative likelihood of hypotheses---that is, whether an agent judges one hypothesis to be more likely than another. However, the model can be naturally extended to explain a broader range of phenomena, including those in which agents state a probability.

As before, free recall is *not* required---the agent need not generate features from memory. For example, in the (Bordalo et al. 2021) experiment, in which agents are rapidly shown a set of words or numbers, it would not be realistic for subjects to remember specific instances and then count them up. Rather, subjects translate the similarities into probabilities. The Luce choice rule (Luce 1959) provides a natural way to do this.

Let $F(\cdot)$ be an increasing continuous function defined on the non-negative real numbers. For example $F(x) = x^\eta$ for $\eta>0$. Assume the setting in the Model Summary. The Luce choice rule gives the following for elicited probability $\Phat$: $$
\Phat(h|d) = \frac{F(\boldsymbol{x}_h\cdot \boldsymbol{x}_d)}{\sum_{h'\in H}F(\boldsymbol{x}_{h'}\cdot \boldsymbol{x}_d)}
\tag{22}
$$ If the question pertains to the number of instances, the agents estimate a quantity $\Nhat$ and then apply $\Phat(h|d)\Nhat$. Restricting attention to $F(x) = x^\eta$, the lower is $\eta$, the more elicited probabilities will shrink toward equal probabilities. Regardless of $\eta$, elicited probabilities will be equal if the inner products are equal and will be one or zero as the relative inner products diverge (preserving the results of Section 4.2.2).

To summarize:

1. Agents form judgments of relative likelihood based on the cosine similarity of the retrieved context vectors (see Model Summary).

2. Agents assess probabilities based on cosine similarity combined with a Luce choice rule.

3. Agents assess quantities by multiplying probability assessments with estimates of the total number of items.

These assumptions suffice to map the associative recognition task into probabilistic judgment. The model could be easily extended to account for processing noise, as in Section 4.2.3.

These assumptions only rely on subjects understanding that probabilities sum to one and knowing, roughly, the number of items they have seen. It is straightforward to show that, given these assumptions, the model satisfies Predictions 1--3 of (Bordalo et al. 2021). The correlational patterns reported by Bordalo et al. (2021) further support the hypothesis of the same fundamental mechanism driving the qualitative likelihood statement and the quantitative probabilistic and numerical ones.[^10]

However, there are circumstances where these assumptions may not be reasonable. One, described by (Bordalo et al. 2023) and in recent work by (Conlon and Kwon 2025), is that the list of possible hypotheses is not obvious. In that case, free recall most likely comes into play, and the probability of any given item may be biased upward or downward based on what the presence of features does to cue or suppress items during free recall. A second is when subjects are explicitly cued with a probability. Because so much of the literature on probabilistic reasoning involves a probability as a cue, we consider one such case in detail.

One example, frequently cited in the context of the representativeness heuristic is (Casscells et al. 1978). Casscells et al. (1978) asked a group of medical professionals the following question: "If a test to detect a disease whose prevalence is 1/1000 has a false positive rate of 5 percent, what is the chance that a person found to have a positive result actually has the disease, assuming that you know nothing about the person's symptoms or signs?" The correct answer is around 1 in 51 (less than $2\%$): 1 of the 1000 will have an accurate positive test, and 5% of the remaining 999 (about 50 people) will have false positives. The mean response was 55.9% and the modal response, given by 45% of the subjects, was 95%.[^11] 18% of the subjects gave the correct answer.

This and similar studies (Eddy 1982) are subject to the criticism that they are asking agents to solve a probability problem, whereas in real-life settings, agents form judgments based on their experience. (Benjamin 2019) surveys the evidence from problems of this kind. Suppose, however, we were to assume that the example was an accurate representation of cases considered by physicians and stored in their memory. Our model would predict that physicians would give an overstated probability of disease, but one that nonetheless is below 50%. However, there is no reason to believe that the example is an accurate representation; physicians may generally handle conditions with greater prevalence. Moreover, 95% itself represents a cue. Thus subjects, drawing from their memory, believe that the test makes disease more likely than otherwise, and then produce the number that is given to them. (Bordalo, Conlon, et al. 2026) consider several examples of incorrect probabilistic reasoning, emphasizing the importance of the cue.

# Results 

## Representativeness in characteristics and college majors 

We first show how the model accounts for the findings of (Kahneman and Tversky 1973). Section 2 describes their Tom W. experiment (henceforth, Experiment 1). Three groups of subjects participated: a base-rate group, a similarity group, and a prediction group. Subjects in the base-rate group, who were not given the description of Tom W., estimated the percentage of first-year graduate students in each of nine fields of study (Kahneman and Tversky 1973, Table 1). This group estimated a mean base rate of 20% for the humanities and education, and 7% for computer science. The similarity group was given the description of Tom W. and asked to rank the nine fields by how similar Tom W. is to the typical graduate student in each. The prediction group was given the same description and asked to rank the fields in order of the likelihood that Tom W. is now a graduate student in each.

The prediction group ranked computer science as the most likely field, with a mean rank of 2.5 out of nine (Kahneman and Tversky 1973, Table 1), and the humanities and education near the bottom, with a mean rank of 7.6. Although the base-rate group had put the prior odds of the humanities and education against computer science at about 3 to 1, more than 95% of the prediction group ranked computer science above the humanities and education. Across the nine fields, the correlation between the mean likelihood rank and the estimated base rate is $-0.65$.

These findings challenge Bayesian updating. The Bayesian posterior equals: $$
P(\textsc{ Field}| \textsc{ Tom}) \propto P(\textsc{ Tom}|\textsc{ Field})\underbrace{P(\textsc{ Field})}_{\text{base rate}}, 
\quad \textsc{ Field}\in\{\textsc{ Computers},\textsc{ Humanities}\}.
\tag{23}
$$ Note that when subjects rank according to the "likelihood" as Kahneman and Tversky (1973) define it, they are ranking according to the posterior -- namely, the probability that Tom W. is majoring in a given subject. This probability is proportional to the probability of finding Tom W. in the subject (sometimes called the likelihood function, not to be confused with the likelihood as defined by Kahneman and Tversky), multiplied by the base rate, or the prior.

Equation 23 shows that all else equal, the higher the base rate, the higher the posterior probability should be. The puzzle arises because these are *negatively* correlated. It is theoretically possible for there to be a negative correlation if there is sufficient variation in $P(\textsc{ Tom}|\textsc{ Field})$ that moves in the opposite direction of the base rate. For example, if subjects observed zero Tom W's among humanities majors, then humanities would receive a low ranking regardless of the base rate. Kahneman and Tversky (1973) attempt to rule this out by asking what percentage of predictions based on the description would be correct. The median answer was low, at 23%. They argue that if subjects were using Bayes' rule, they should have ranked the fields close to their base rates rather than updating based on a description. Indeed, a Bayesian reading of this result would be knife-edge: it requires that the share of students resembling Tom W. fall with a field's base rate by just enough to reverse the ranking. However, the fact that Bayesian reasoning cannot be completely ruled out is a drawback of this study.

Unlike the Bayesian model, our model can reproduce the result under a wide range of parameters. The cue is the description of Tom W. whereas the targets are the various fields of study (majors). Assume there are 7 computer science majors for every 20 humanities majors, matching the base rates. Assume for simplicity that all computer science majors resemble Tom W., but half of the humanities majors do so. In this case, memory databases will be such that $$\begin{eqnarray*}
\boldsymbol{x}_{\textsc{ Computers}}\cdot \boldsymbol{x}_{\textsc{ Tom}}& \propto &
 \frac{P(\textsc{ Computers},\textsc{ Tom})}{\sqrt{P(\textsc{ Computers})}}
 = \frac{7}{\sqrt{7}}\\
\boldsymbol{x}_{\textsc{ Humanities}}\cdot \boldsymbol{x}_{\textsc{ Tom}}& \propto &
 \frac{P(\textsc{ Humanities},\textsc{ Tom})}{\sqrt{P(\textsc{ Humanities})}}
 = \frac{10}{\sqrt{20}}
\end{eqnarray*}$$ and thus, $\boldsymbol{x}_{\textsc{ Computers}}\cdot \boldsymbol{x}_{\textsc{ Tom}}>\boldsymbol{x}_{\textsc{ Humanities}}\cdot \boldsymbol{x}_{\textsc{ Tom}}$. Assuming (as (Kahneman and Tversky 1973) implicitly do) that the memory databases on average are the same among the prediction group that assesses likelihoods as the base-rate group that assesses base rates, this would explain why computer science is judged as a more likely major for Tom W. than is the humanities.

Bayesian inference leads to the opposite conclusion in this case: $$\begin{eqnarray*}
P(\textsc{ Computers}\cond \textsc{ Tom}) & \propto & P(\textsc{ Tom}\cond\textsc{ Computers})P(\textsc{ Computers}) = P(\textsc{ Tom},\textsc{ Computers}) = 7/27 \\
 P(\textsc{ Humanities}\cond\textsc{ Tom}) & \propto & P(\textsc{ Tom}\cond\textsc{ Humanities})P(\textsc{ Humanities}) = P(\textsc{ Tom},\textsc{ Humanities}) = 10/27
\end{eqnarray*}$$ Thus the model accounts for the Tom W. experiment in (Kahneman and Tversky 1973).

Our result also explains the high correlation between similarity and the likelihood ranking. The similarity group's mean ranks nearly coincide with the likelihood ranks of the prediction group: computer science is the most similar field, with a mean rank of 2.1, the humanities and education rank 7.2, and the correlation between the two sets of mean ranks across the nine fields is $0.97$. Our model gives the term "similarity" a precise meaning -- contextual similarity, the inner product of the context vectors.

To conclude, instances of Tom W. appear more frequently among humanities majors than computer science majors, but the association is weaker because there are many other types of people majoring in the humanities. Table 1 maps the Tom W. experiment and the words/numbers experiment (to be explained in the section that follows) into our notation.

 ----------------- -- ---------------- -- ----------------------------- -- ----------------------- -- --
 Role in Theorem 1 Kahneman and Tversky (1973) Bordalo et al. (2021) 
 cognitive model notation experiment experiment 
 Cue $d$ Tom W. Number 
 Decoy $-d$ Other people Word 
 Target 1 $h$ Computer science Orange 
 Target 2 $-h$ Humanities Blue 
 ----------------- -- ---------------- -- ----------------------------- -- ----------------------- -- --

 : Mapping between cognitive model and experimental settings

## Representativeness in abstract images 

We next consider (Bordalo et al. 2021), henceforth, Experiment 2. In this experiment, associations are formed only during the presentation of the items, ruling out the possibility that the subject learned biased conditional probabilities outside of the experiment. This controlled setting also allows the experimenter to vary the number of targets and decoys and assess how this affects likelihood judgments. For these reasons, we emphasize the results in this study when we fit the model to the data. We describe the design, then the qualitative predictions of the model, then its quantitative fit.

### Method 

Bordalo et al. (2021) randomly assign subjects to one of two treatments. Each subject sees a sequence of 50 abstract images. In the first treatment, they see 10 orange numbers, 15 blue numbers, and 25 gray shapes (*gray* treatment). In the second treatment, they see 10 orange numbers, 15 blue numbers, and 25 blue words (the *blue* treatment). Subjects are then asked "An image was randomly drawn from the images that were just shown to you. The chosen image showed a number. What is the likely color of the chosen image?" In Study 2, $k$ of the 25 blue words in the blue treatment are replaced with orange words, for $k\in\{0, 1, 3, 6, 10, 22\}$.

### Qualitative results 

Bordalo et al. (2021) find the following two results. First, subjects are significantly more likely to say that orange is the more likely color in the blue treatment versus the gray treatment. Second, the percentage of subjects who say that orange is the most likely color declines with $k$, as $k$ blue words are replaced with $k$ orange words. (Bordalo et al. 2021) also ask questions regarding the probability and number of orange words. Section 3.3 shows how the model can be extended to handle probabilistic questions, and then shows that our model matches results analogous to these two for probability judgments.

Table 1 illustrates the mapping between this setting and our model. The cue $d=\textsc{ Number}$ and the decoy $-d$ is shape in the gray treatment and word in the blue treatment. The targets are the colors $h=\textsc{ Orange}$ and $-h=\textsc{ Blue}$.[^12] In Section 3.1, we showed how the model can produce differential results for the blue versus gray treatment in a toy example. We now use the numbers from the (Bordalo et al. 2021) experiment. We find, for the gray treatment, $$\begin{eqnarray*}
\boldsymbol{x}_{\textsc{ Blue}}\cdot \boldsymbol{x}_{\textsc{ Number}}& = & \frac{P_g(\textsc{ Blue},\textsc{ Number})}{\sqrt{P_g(\textsc{ Blue})P_g(\textsc{ Number})}} =
 \frac{15}{\sqrt{15}\sqrt{15+10}} = 0.77 \\
\boldsymbol{x}_{\textsc{ Orange}}\cdot \boldsymbol{x}_{\textsc{ Number}}& = & \frac{P_g(\textsc{ Orange},\textsc{ Number})}{\sqrt{P_g(\textsc{ Orange})P_g(\textsc{ Number})}} =
 \frac{10}{\sqrt{10}\sqrt{15+10}} = 0.63
\end{eqnarray*}$$ Under the gray treatment, the agent correctly recalls a greater likelihood that the number is blue.

In contrast, in the blue treatment, $$\begin{eqnarray*}
\boldsymbol{x}_{\textsc{ Blue}}\cdot \boldsymbol{x}_{\textsc{ Number}}& = & \frac{P_b(\textsc{ Blue},\textsc{ Number})}{\sqrt{P_b(\textsc{ Blue})P_b(\textsc{ Number})}} =
 \frac{15}{\sqrt{15+25}\sqrt{15+10}} = 0.47 \\
\boldsymbol{x}_{\textsc{ Orange}}\cdot \boldsymbol{x}_{\textsc{ Number}}& = & \frac{P_b(\textsc{ Orange},\textsc{ Number})}{\sqrt{P_b(\textsc{ Orange})P_b(\textsc{ Number})}} =
 \frac{10}{\sqrt{10}\sqrt{15+10}} = 0.63
\end{eqnarray*}$$ The introduction of blue words weakens the association between the color blue and numbers, so that, under the blue treatment, the agent incorrectly recalls a greater likelihood of the number being orange: $$P_b(\textsc{ Orange}|\textsc{ Number}) > P_b(\textsc{ Blue}|\textsc{ Number})\sqrt{\frac{P_b(\textsc{ Orange})}{P_b(\textsc{ Blue})}}.$$ However, $$P_g(\textsc{ Orange}|\textsc{ Number}) < P_g(\textsc{ Blue}|\textsc{ Number})\sqrt{\frac{P_g(\textsc{ Orange})}{P_g(\textsc{ Blue})}}. 
$$

To build intuition regarding the second result, we add an orange word, 'DOG,' to our toy model from Section 3.1. The new memory fills the fourth row of $M$. Note that the first three rows of $M$ are the same as what we had before adding an orange word. $$
M = \begin{blockarray}{rccccc}
 & \textsc{ Number}& \textsc{ Word}& \textsc{ Blue}& \textsc{ Orange}& \cdots \\
\begin{block}{r[ccccc]}
 blue `5' & 1 & 0 & 1 & 0 & \cdots \\
 orange `3' & 1 & 0 & 0 & 1 & \cdots \\
 blue `CAT' & 0 & 1 & 1 & 0 & \cdots \\
 orange `DOG' & 0 & 1 & 0 & 1 & \cdots \\
 & \vdots & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}
\tag{24}
$$ As in Study 1, subjects are asked "What is the likely color of the number?" The cue, feature 'Number,' retrieves context $$
\boldsymbol{x}_{\textsc{ Number}}\propto M f_{\textsc{ Number}}= \myvectoriv{1}{1}{0}{0} \propto
\myvectoriv{1/\sqrt{2}}{1/\sqrt{2}}{0}{0}.
\tag{25}
$$ The answer can only be blue or orange. We find the following retrieved contexts: $$\boldsymbol{x}_{\textsc{ Blue}}= \begin{bmatrix} 1/\sqrt{2} \\ 0 \\ 1/\sqrt{2} \\0
\end{bmatrix}, \quad
\boldsymbol{x}_{\textsc{ Orange}}= \begin{bmatrix} 0 \\ 1/\sqrt{2} \\ 0 \\ 1/\sqrt{2} 
\end{bmatrix}.$$ Now, orange and blue are equally good matches for the cue 'Number': $$\begin{array}{ccc}
 \boldsymbol{x}_{\textsc{ Number}}\cdot \boldsymbol{x}_{\textsc{ Blue}}& = &
 \boldsymbol{x}_{\textsc{ Number}}\cdot \boldsymbol{x}_{\textsc{ Orange}}.
 \end{array}$$

In general, suppose we replace $k$ blue words in the blue treatment with $k$ orange words. Using numbers from the experiment: $$
\boldsymbol{x}_{\textsc{ Blue}}\cdot \boldsymbol{x}_{\textsc{ Number}}= \frac{P_b(\textsc{ Blue},\textsc{ Number})}{\sqrt{P_b(\textsc{ Blue})P_b(\textsc{ Number})}} =
 \frac{15}{\sqrt{15+25 - k}\sqrt{15+10}}
$$ and $$\boldsymbol{x}_{\textsc{ Orange}}\cdot \boldsymbol{x}_{\textsc{ Number}}= \frac{P_b(\textsc{ Orange},\textsc{ Number})}{\sqrt{P_b(\textsc{ Orange})P_b(\textsc{ Number})}} =
 \frac{10}{\sqrt{10 + k}\sqrt{15+10}}$$ At around $k = 5.4$, the model no longer predicts that subjects will recall that orange is more likely.

### Quantitative results 

Our model abstracts from initial associations and contextual dynamics. These introduce noise in retrieval which we capture by assuming that inner products are perceived with noise -- a standard assumption in the memory literature (Hockley and Murdock 1987). The addition of a single parameter allows the model to quantitatively fit the data of (Bordalo et al. 2021).

In this extension, the criterion for stating orange is more likely is $$(\boldsymbol{x}_{\textsc{ Orange}}\cdot \boldsymbol{x}_{\textsc{Number}})e^{\tilde{\epsilon}_{\textsc{Orange}}} > \left(\boldsymbol{x}_{\textsc{Blue}}\cdot\boldsymbol{x}_{\textsc{Number}}\right)e^{\tilde{\epsilon}_{\textsc{Blue}}},$$ where $\tilde{\epsilon}$ are agent-specific random variables.[^13] Substituting into the solution and expressing in terms of the error terms, this threshold is equivalently $$\frac{P_b(\textsc{ Orange},\textsc{ Number})}{P_b(\textsc{ Blue},\textsc{ Number})}\sqrt{\frac{P_b(\textsc{ Blue})}{P_b(\textsc{ Orange})}} > e^{\tilde{\epsilon}_{\textsc{Blue}} -\tilde{\epsilon}_{\textsc{Orange}}}.$$ Taking the log and substituting in the values from (Bordalo et al. 2021), we find that a subject in the gray treatment states that orange is more likely if $$\log\left(\frac{10}{15}\right) + \frac{1}{2}\log\left(\frac{15}{10}\right) \approx -0.20 > \tilde{\epsilon}_{\textsc{Blue}} -\tilde{\epsilon}_{\textsc{Orange}},$$ and a subject in the blue treatment will say that orange is more likely if $$\log\left(\frac{10}{15}\right) + \frac{1}{2}\log\left(\frac{40}{10}\right) \approx 0.29 > \tilde{\epsilon}_{\textsc{Blue}} -\tilde{\epsilon}_{\textsc{Orange}}.$$ The latter criterion is more likely to be met, so those in the blue condition will tend to respond orange at a higher rate.

Suppose now that $\tilde{\epsilon}_{\textsc{Blue}}$ and $\tilde{\epsilon}_{\textsc{Orange}}$ are iid normally distributed. In this case, their difference $$\tilde{\epsilon} \equiv \tilde{\epsilon}_{\textsc{Blue}} -\tilde{\epsilon}_{\textsc{Orange}} \sim N(0,\sigma^2)$$ for some variance $\sigma^2$. Under this assumption, the proportion of subjects who judge orange numbers to be more likely than blue numbers will simply be given by the normal CDF. Let $\Phi(z)$ denote the standard normal CDF. The proportion in the gray treatment equals $$\Phi\left(\frac{1}{\sigma}\left(\log\left(\frac{10}{15}\right) + \frac{1}{2}\log\left(\frac{15}{10}\right)\right)\right),$$ and the proportion in the blue treatment will equal $$\Phi\left(\frac{1}{\sigma}\left(\log\left(\frac{10}{15}\right) + \frac{1}{2}\log\left(\frac{40}{10}\right)\right)\right).$$ The latter is larger than the former, as found in the experiment.

For Study 2, we want to know how the answer changes if we replace the $k$ blue words in the blue treatment with the $k$ orange words. In this case, the subject will say that orange is more likely if $$\log\left(\frac{10}{15}\right) + \frac{1}{2}\log\left(\frac{40-k}{10+k}\right) > \tilde{\epsilon},$$ which is less likely to be true for high values of $k$. The proportion of subjects is then $$\Phi\left(\frac{1}{\sigma}\left(\log\left(\frac{10}{15}\right) + \frac{1}{2}\log\left(\frac{40-k}{10+k}\right)\right)\right),$$ which falls in $k$, matching the experimental results.

#### Model fit.

To fit the model to (Bordalo et al. 2021), we estimate $\sigma$ by minimizing the distance between all moments in the data and model, where the data come from Figures 1 and 2 of (Bordalo et al. 2021). Specifically, we estimate $\sigma$ to be $$\hat{\sigma} = \underset{\sigma}{\text{argmin}} \biggl\{\text{error}(\sigma)^\top\text{error}(\sigma)\biggr\},$$ where $\text{error}(\sigma)$ is a vector of (percent) errors with $j$th element $$\text{error}_j(\sigma) = \frac{\textrm{data moment}_j - \textrm{model moment}_j(\sigma)}{\textrm{data moment}_j}.$$ This procedure gives an estimate of $\hat{\sigma} = 1.37$. Figures 3 and 4 plot the resulting moments, and show that the model provides an excellent fit across the experimental conditions.

<figure id="fig:BCGSS_fig1_est" data-latex-placement="p">
<img src="../Code/plots/BCGSS_1_est" style="width:50.0%" />
<figcaption>Study 1, Figure 1 of <span class="citation" data-cites="Bordetal:21Rep">(Bordalo et al. 2021)</span>. The noise parameter <span class="math inline"><em>σ</em></span> is estimated to match all moments in Figures 3 and 4.</figcaption>
</figure>

<figure id="fig:BCGSS_fig2_est" data-latex-placement="p">
<figure>
<img src="../Code/plots/BCGSS_2a_est" />
<figcaption><span class="citation" data-cites="Bordetal:21Rep">Bordalo et al. (2021)</span> Figure 2a</figcaption>
</figure>
<figure>
<img src="../Code/plots/BCGSS_2b_est" />
<figcaption><span class="citation" data-cites="Bordetal:21Rep">Bordalo et al. (2021)</span> Figure 2b</figcaption>
</figure>
<figcaption>Study 2, Figure 2 of <span class="citation" data-cites="Bordetal:21Rep">(Bordalo et al. 2021)</span>. The noise parameter <span class="math inline"><em>σ</em></span> is estimated to match all moments in Figures 3 and 4.</figcaption>
</figure>

## Conjunction fallacy 

(Tversky and Kahneman 1983) show that subjects will sometimes judge a conjunction of two statements to be significantly more likely than one of the constituent statements, a violation of the laws of probability that they call the *conjunction fallacy*. We describe one of their experiments, henceforth, Experiment 3, in detail.

 Possibilities for Linda Possibilities for Bill
 ------------------------------------------------------ --------------------------------------------------
 Linda is a teacher in elementary school. Bill is a physician who plays poker for a hobby.
 Linda works in a bookstore and takes Yoga classes. Bill is an architect.
 Linda is active in the feminist movement. (F) Bill is an accountant. (A)
 Linda is a psychiatric social worker. Bill plays jazz for a hobby. (J)
 Linda is a member of the League of Women Voters. Bill surfs for a hobby.
 Linda is a bank teller. (T) Bill is a reporter.
 Linda is an insurance salesperson. Bill is an accountant who plays jazz for a
 Linda is a bank teller and is active in the feminist hobby. (A&J)
 movement. (T&F) Bill climbs mountains for a hobby.

 : This table lists the possibilities given to subjects in the conjunction experiment of (Tversky and Kahneman 1983). See the main text for details about the experiment.

\

In this experiment, subjects read a description of a woman named Linda and a man named Bill. About Linda, they read: "Linda is 31 years old, single, outspoken, and very bright. She majored in philosophy. As a student, she was deeply concerned with issues of discrimination and social justice, and also participated in anti-nuclear demonstrations." About Bill, they read: "Bill is 34 years old. He is intelligent, but unimaginative, compulsive, and generally lifeless. In school, he was strong in mathematics but weak in social studies and humanities." Subjects were then asked to rank, in order of likelihood, the possibilities given in Table 2. Over 80% of subjects rank the conjunction above one of its constituents: T&F above T for Linda and A&J above J for Bill.

In the previous section, the possible targets were mutually exclusive: for example, a number could be either blue or orange, but not both. We now relax that assumption and show how the model explains the conjunction fallacy. We first give an example and then the general result. Consider subjects asked to rank the probability that Bill is an accountant (A), a jazz player (J), or both (A $\cap$ J) (see Table 2). While Bill as presented in the (Tversky and Kahneman 1983) experiment may be a composite representation, we simplify notation by representing Bill as a single feature, $f_{\textsc{ Bill}}$. Assume Bill is seen in a context that makes it clear that he is an accountant. Subjects see jazz players, and they also see accountants who are not Bill. With $M_0$ equal to the zero matrix, these memories fill three rows of $M$: $$
M = \begin{blockarray}{rcccc}
 & \sc Bill & \sc Accountant (A) & \sc Jazz player (J) & \cdots \\
\begin{block}{r[cccc]}
 Bill as accountant & 1 & 1 & 0 & \cdots \\
 an accountant & 0 & 1 & 0 & \cdots \\
 a jazz player & 0 & 0 & 1 & \cdots \\
 & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}
\tag{26}
$$ In the experiment, the cue is the feature 'Bill': $$\boldsymbol{x}_{\textsc{ Bill}}\equiv \frac{M f_{\textsc{ Bill}}}{\norm{Mf_{\textsc{ Bill}}}} = \myvectoriii{1}{0}{0},$$ which picks up the single context in which Bill is seen.

The targets are Accountant together with Jazz, Accountant, and Jazz. The conjunction is the composite representation with a one in the place of each of its two features, $f_{\textsc{ A}}+ f_{\textsc{ J}}$. Retrieved contexts equal: $$\begin{eqnarray}
\boldsymbol{x}_{\textsc{
 A}\cap\textsc{ J}}& \equiv & \frac{M(f_{\textsc{ A}}+ f_{\textsc{ J}}) }{\norm{M(f_{\textsc{ A}}+ f_{\textsc{ J}}) }} =
 \begin{bmatrix} 1/\sqrt{3} \\ 1/\sqrt{3} \\ 1/\sqrt{3}\end{bmatrix}\\
\boldsymbol{x}_{\textsc{ A}}& \equiv & \frac{Mf_{\textsc{ A}}}{\norm{Mf_{\textsc{ A}}}} = \begin{bmatrix}
 1/\sqrt{2} \\ 1/\sqrt{2} \\ 0 \end{bmatrix}\\
\boldsymbol{x}_{\textsc{ J}}& \equiv & \frac{Mf_{\textsc{ J}}}{\norm{Mf_{\textsc{ J}}} } = \myvectoriii{0}{0}{1}
\end{eqnarray}$$ From which we see that $$\boldsymbol{x}_{\textsc{ Bill}}\cdot \boldsymbol{x}_{\textsc{ A}}> \boldsymbol{x}_{\textsc{ Bill}}\cdot \boldsymbol{x}_{\textsc{
 A}\cap\textsc{ J}}> \boldsymbol{x}_{\textsc{ Bill}}\cdot \boldsymbol{x}_{\textsc{ J}}.$$ Rather than assessing probabilities through traditional inference (which would lead, through the laws of probability, to the chance of Accountant and Jazz player being less than or equal to Jazz player), subjects assess probabilities through context matches with a target. Because Accountant and Jazz player contains within it the word "Accountant," this composite feature brings up the context associated with Accountant. While not as good a match as Accountant on its own, it is still better than Jazz on its own.

To generalize from this specific example, we translate the problem into the formal language of Section 3. Recall that $\Omega = H\times D$. Implicit in this definition is that members of the population are identified by a single hypothesis and a single cue. We now allow members to be potentially identified by two hypotheses, $h_1$ and $h_2$ in $H$, as well as by a cue.

It is useful to allow agents to view some of the features of a member and not others: an agent may observe someone to be an accountant but not know if the person also plays jazz. Probabilities refer to what an experience presents: $P(h_1)$ is the probability that an experience presents $h_1$, whether or not it presents anything else; $P(h_1\cap h_2)$ is the probability that it presents both $h_1$ and $h_2$; and $P(h_1,d)$ is the probability that it presents $h_1$ together with $d$. Clearly $P(h_1\cap h_2)\leq P(h_1)$, with a strict inequality provided that $P$ allows some instances of $h_1$ to occur without $h_2$.

Each hypothesis and the cue are single features. The conjunction target $h_1\cap h_2$ is the composite representation $f_{h_1} + f_{h_2}$. When cued with $d$, the agent ranks the conjunction target as more likely than $h_1$ if $$
\boldsymbol{x}_d\cdot \boldsymbol{x}_{h_1\cap h_2} > \boldsymbol{x}_d \cdot \boldsymbol{x}_{h_1},
\tag{30}
$$ where $\boldsymbol{x}_{h_1\cap h_2} \propto M (f_{h_1} + f_{h_2})$, as in the Model Summary.

In this setting, the conjunction fallacy arises under the following conditions.[^14]

**Theorem 5**. *Suppose that $M_0$ is the zero matrix and that the agent's sample matches the population in that items appear in their correct proportions. Then $$\begin{eqnarray}
\boldsymbol{x}_d\cdot \boldsymbol{x}_{h_1\cap h_2} & = & 
\frac{P(h_1,d)+P(h_2,d)}{\sqrt{(P(h_1)+P(h_2)+2P(h_1\cap h_2)) P(d)}} \tag{31}\\
\boldsymbol{x}_d\cdot \boldsymbol{x}_{h_1} & = & \frac{P(h_1,d)}{\sqrt{P(h_1)P(d)}}. \tag{32}
\end{eqnarray}$$ Moreover, (30) is equivalent to: $$
1 + \frac{P(h_2|d)}{P(h_1|d)} >
\sqrt{1+\frac{P(h_2)}{P(h_1)}+2P(h_2|h_1)}.
\tag{33}
$$*

*Proof.* See Appendix A. ◻

This application highlights the importance of the cognitive foundation of our model. Simply applying the probability rule on the right-hand side of (16) to the conjunction need not lead to the conjunction fallacy. Suppose, for instance, that there are no observations of Bill as a jazz player. According to (16), the subject would rank the probability as zero. In contrast, the model above allows the features jazz and accountant to work together, so that relevant instances are still brought to mind: the assessed probability that Bill could be both a Jazz player and an accountant is still greater than zero, though less than an accountant alone.[^15]

## Target fan 

The preceding sections use associative recognition to explain the representativeness heuristic. The experiment described in this section, henceforth, Experiment 4, completes the circle by creating representativeness in a paired-associates task (see Online Appendix B for details). We adapt the name--face associative recognition paradigm of ([Pantelis et al.] 2008), holding fixed how often a face is studied with its name while varying the number of other faces associated with that name. In our model, a name becomes less representative of a face as it becomes associated with more faces. The experiment tests whether recognition of a name--face pair declines as *target fan* (the number of faces associated with the target name) increases. The term "fan" comes from the fan effect: (Anderson 1974) shows that the time to recognize a studied sentence increases with the number of studied sentences that share its person or its location. In studies of cued recall, increasing the number of associations to both the cue and the target item decreases recall performance (McGovern 1964). Because people ordinarily recall a name when they see a face rather than the reverse, we retain the cue-target terminology even though we test memory via associative recognition: after studying a list of name--face pairs, subjects judge whether a pair shown at test matches one they had previously studied.

### Method 

#### Subjects.

We recruited subjects through Prolific, an online recruitment platform, commonly used in social science research. Subjects were eligible if they were at least 18 years old, were born in and resided in the United States, reported English as their first and primary language, had completed at least secondary education, had a Prolific approval rate of at least $95\%$. 248 subjects completed the experiment and passed an attention check. The median completion time was approximately 19.5 minutes. Subjects received $\$7$ for completing the experiment. We exclude four subjects who timed out on more than half of the trials (three of whom responded on no trial and one that responded on a single trial), leaving a final sample of 244. Their mean age is 40.7 years, and the male-face and female-face stimulus conditions (described below) are evenly represented.

#### Stimuli.

We selected facial photographs from the Chicago Face Database (Ma et al. 2015). We constructed two stimulus sets: White male faces paired with common male first names and White female faces paired with common female first names. Each subject sees stimuli from only one set. For each subject, we drew nine names from the corresponding pool of 30 common English first names of one or two syllables. We selected the names to be familiar to English-speaking subjects and screened them to limit phonological similarity within the pool.

Each study list consists of 16 faces ($d$) paired with nine names ($h$). Every face is associated with exactly one name, but names vary in the number of faces with which they are paired. Four names are each paired with one face (fan one), three names are each paired with two faces (fan two), and two names are each paired with three faces (fan three). Name--face pairings vary across subjects, such that the same face can be paired with different names, and the same name can appear at each of the three fan levels. This ensures that target fan is not mechanically associated with a particular name or face.

Each face appears once in a study list, so $P(d) = 1/16$. Each target pair (a face shown with the name it was studied with) also appears once, so $P(h,d)=1/16$, while a name of fan $f$ appears $f$ times, so $P(h)=f/16$. The cue fan is thus one for every face, and the target fan is $f$. By Theorem 1, the *contextual similarity* of a target pair is therefore $$
\boldsymbol{x}_h\cdot \boldsymbol{x}_d \; = \;
\frac{1/16}{\sqrt{(f/16)(1/16)}} \; = \; \frac{1}{\sqrt{f}}.
\tag{34}
$$

Figure 5 illustrates the experimental manipulation.

<figure id="fig:alardesign" data-latex-placement="htbp">

<figcaption>Each of the 16 faces in a study list is paired with exactly one name, so the probability of the correct name given the face is one for every target pair. Four names are paired with one face, three names with two faces, and two names with three faces. The figure shows one name at each fan level and the contextual similarity values implied by Equation (34).</figcaption>
</figure>

#### Procedure.

After viewing the instructions, subjects answer an attention check asking how many name--face pairs they will learn; those who answer incorrectly cannot continue. Subjects then complete a 64-trial same--different task adapted from ([Pantelis et al.] 2008) to familiarize them with the faces. On each trial, two faces from the study list appear side by side for 1.5 seconds, and subjects judge whether they depict the same person or two different people. The task consists of 32 same-person and 32 different-person trials. Each face from the study list appears in two same-person trials and four different-person trials.

The main task consists of six study--test cycles. In each study phase, the 16 name--face pairs appear once each for three seconds per pair, with a half-second interval between pairs. Their presentation order is randomized in each cycle, subject to two constraints: the same name never appears twice in a row, and no face occupies the same serial position as in the previous cycle.

A recognition test immediately follows each study phase. Each studied face appears once in the test. In each cycle, eight faces are randomly selected to appear with their target names (target trials); the remaining eight appear in rearranged pairs, each with a different name from the study list (lure trials), reshuffled so that no face appears with its own name. On each trial, subjects judge whether the name--face pairing is correct, reporting their confidence on a six-point scale ranging from 1 (sure the pair is incorrect) to 6 (sure the pair is correct). Subjects have five seconds to respond. A one-second interval separates the test trials, during which an asterisk appears on screen.

Subjects study the same 16 name--face pairs in all six cycles. Only which faces appear in target or lure trials changes across cycles, so a studied pair need not appear as a target trial in every cycle. Each subject completes 96 recognition trials, comprising 48 target trials and 48 lure trials. After the final recognition test, subjects complete a short questionnaire on demographics and any strategies they used during the experiment.

### Results 

As commonly used in the memory literature, confidence judgments provide a more fine-grained readout of memorability than traditional 'Yes' vs. 'No' judgments (Murdock 1974; Kahana 2012). Using our standard 6-point rating scale, we assign the label 'Yes' to confidence ratings 4--6 and 'No' to ratings 1--3. A *hit* occurs when a target pair receives a rating of 4--6; a *false alarm* occurs when a lure pair receives a rating of 4--6. We count trials with no response as misses on target trials and correct rejections on lure trials. Our secondary outcome is the six-point confidence rating itself, which we analyze with an ordered probit model. Trials with no response are excluded from this analysis.

**Familiarization task.** Subjects respond correctly on $95.4\%$ of trials in the introductory 64-trial same--different task. Accuracy improves over the task: on same-person trials, it rises from $0.924$ in the first eight trials to $0.948$ in the last eight \[$t=2.11$, $p=0.036$\]; on different-person trials, it rises from $0.937$ to $0.971$ over the corresponding blocks \[$t=3.58$, $p<0.001$\]. These results indicate that subjects discriminate among the faces with high accuracy before studying their names.

**The effect of target fan on target pairs.** Our primary question is whether recognition of a studied name--face pair declines with the fan of its name. Figure 6 shows that hit rates decline with target fan. Mean hit rates are $0.874$, $0.838$, and $0.825$ at fans one, two, and three, respectively. Thus, target pairs with fan-one names are recognized $4.8$ percentage points more often than those with fan-three names.

<figure id="fig:alarfan" data-latex-placement="!ht">
<img src="../experiment/figures/rate_by_fan" />
<figcaption>Filled circles show mean hit rates for target pairs by the fan of the target name; open circles show mean false-alarm rates for lure trials by the fan of the presented name. The vertical axis is broken between 0.35 and 0.75. Each point averages the individual rates of the 244 subjects at that fan level. Error bars show 95% confidence intervals calculated using standard errors across subjects. Dashed lines show the rates predicted by Equation 38 with <span class="math inline"><em>κ</em> = 0.028</span>, <span class="math inline"><em>σ</em> = 2.02</span>, and <span class="math inline"><em>b</em> = −0.20</span>, chosen to minimize the sum of squared percent errors across the six rates, as described in the model fit below.</figcaption>
</figure>

To assess this effect, we estimate the following specification on target trials: $$
 y_{ist}=\alpha_i+\gamma_s+\beta\left(\boldsymbol{x}_{h_{ist}}\cdot\boldsymbol{x}_{d_{ist}}\right)+\varepsilon_{ist},
 \tag{35}
$$ where $i$ indexes subjects, $s$ study--test cycles, and $t$ recognition trials. The terms $\alpha_i$ and $\gamma_s$ denote subject and cycle fixed effects, respectively. Each subject studies names at all three fan levels, allowing us to identify $\beta$ from within-subject differences in contextual similarity while accounting for subject-level differences in memory and in the recognition criterion. Standard errors are clustered by subject to allow for correlation across a subject's trials. For a target pair with target fan $f$, contextual similarity, $\boldsymbol{x}_{h_{ist}}\cdot\boldsymbol{x}_{d_{ist}}$, equals $1/\sqrt{f}$. Table 3 reports estimates for two outcomes: the hit indicator and the six-point confidence rating.

In column (1) of Table 3, the coefficient on contextual similarity is $0.114$ \[$t=5.23$\]. Moving from fan three to fan one increases contextual similarity from $1/\sqrt{3}$ to $1$, implying a $0.114 \times (1-1/\sqrt{3}) \approx 0.048$ increase in the probability of recognizing a target pair, or $4.8$ percentage points. Column (3) uses the full confidence scale. The ordered probit coefficient is $0.73$ \[$t=7.73$\], so moving from fan three to fan one raises the latent index by $0.31$ standard deviations. Mean confidence ratings decline from $5.23$ at fan one to $5.03$ at fan two and $4.95$ at fan three. Thus, target fan affects whether subjects recognize a target pair and how confidently they do so.

+:--------------------------------------+:---------:+:-----------------:+:------------:+:---------------:+
| | Hit | Confidence rating (1--6) |
+---------------------------------------+-------------------------------+--------------------------------+
| | linear probability | ordered probit |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| | \(1\) | \(2\) | \(3\) | \(4\) |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| Contextual similarity, $1/\sqrt{f}$ | 0.114 | | 0.732 | |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| | (5.23) | | (7.73) | |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| Fan $=1$ | | 0.048 | | 0.307 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| | | (5.16) | | (7.63) |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| Fan $=2$ | | 0.012 | | 0.074 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| | | (1.55) | | (2.38) |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| Ratio $\hat\delta_1/\hat\delta_2$ | | 3.86 | | 4.14 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| \% CI (Fieller) | | $[1.80,\,\infty)$ | | $[2.39,\,20.6]$ |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| $p$-value: $\delta_1/\delta_2 = 3.26$ | | 0.749 | | 0.467 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| $p$-value: $\delta_1/\delta_2 = 2$ | | 0.109 | | 0.005 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| Observations | 11,712 | 11,712 | 11,480 | 11,480 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+
| Mean dep. var., fan 3 | 0.826 | 0.826 | 4.954 | 4.954 |
+---------------------------------------+-----------+-------------------+--------------+-----------------+

: The table reports estimates on target trials. Columns (1) and (2) are linear probability models for a hit indicator; columns (3) and (4) are ordered probit models for the six-point confidence rating, with coefficients in units of the latent-index standard deviation. Columns (1) and (3) estimate Equation 35, with contextual similarity, $1/\sqrt{f}$, as the regressor; columns (2) and (4) estimate Equation 36, with indicators for fan one and fan two, and fan three as the omitted category. The lower panel reports the ratio of the fan-one to the fan-two coefficient, its 95% Fieller confidence set, and Wald tests of the ratio against $3.26$ (linearity in contextual similarity) and $2$ (linearity in fan). All columns include subject and cycle fixed effects. Trials with no response are coded as zero in columns (1)--(2) and excluded from columns (3)--(4). $t$-statistics (in parentheses) are based on standard errors clustered by subject.

**Functional form.** Equation 35 specifies the probability of recognition as linear in contextual similarity, $1/\sqrt{f}$. This first-order approximation follows from the recognition rule in Equation 10 with an additive error and subject-specific recognition criteria $c_{\rm recog}$, which are absorbed by subject fixed effects.[^16] To assess this functional form, we estimate the unrestricted specification $$
y_{ist}=\alpha_i+\gamma_s
+\delta_1\mathbf{1}\{f_{ist}=1\}
+\delta_2\mathbf{1}\{f_{ist}=2\}
+\varepsilon_{ist},
\tag{36}
$$ where $f_{ist}$ is the fan of the target name and fan three is the omitted category. Linearity in contextual similarity implies the restriction $$
H_0:\quad
\frac{\delta_1}{\delta_2}
= \frac{1-1/\sqrt{3}}{1/\sqrt{2}-1/\sqrt{3}}
\approx 3.26 .
\tag{37}
$$

The unrestricted estimates in columns (2) and (4) of Table 3 exhibit the ordering the model predicts: the fan-one coefficient exceeds the fan-two coefficient, and both are positive relative to fan three. The estimated ratio $\hat\delta_1/\hat\delta_2$ is $3.9$ in the linear probability model and $4.1$ in the ordered probit, and Wald tests do not reject the restriction in Equation 37 for either specification ($p=0.75$ and $0.47$, respectively). The ratios are imprecisely estimated, however: their 95% confidence intervals have lower bounds of $1.8$ and $2.4$, respectively, and upper bounds that are uninformative. Both point estimates imply that pairing a name with a second face lowers recognition by more than pairing it with a third, as the model predicts. A ratio of two, corresponding to linearity in fan, is rejected in the ordered probit \[$p=0.005$\] but not in the linear probability model \[$p=0.11$\].

**False-alarm rates on lure pairs.** The model assigns a contextual similarity of zero to every lure pair, regardless of the fan of the presented name.[^17] With a single recognition criterion, the model therefore predicts the same false-alarm rate at every fan level. To assess this prediction, we examine whether false-alarm rates vary with the fan of the presented name. False-alarm rates are $0.241$, $0.278$, and $0.280$ for fans one, two, and three, respectively (see Figure 6). In column (1) of Table 4, presenting a fan-one rather than fan-three name lowers the false-alarm rate by $3.9$ percentage points \[$t=-4.16$\]. The difference between fans two and three is not statistically significant, but a joint test rejects the null that both fan coefficients are zero \[$F=10.42$\].

The ordered probit for the six-point confidence rating in column (2) of Table 4 shows the same pattern. Presenting a fan-one rather than a fan-three name lowers the latent index by $0.18$ standard deviations \[$t=-5.99$\], and the two fan coefficients are jointly significant \[$\chi^2 = 38.01$\]. A recognition criterion that depends on the fan of the presented name can account for this pattern; we return to it in the model fit below.

 ------------------------------------------------------------- ---------------------------- ----------------------------
 False alarm Confidence rating (1--6)
 linear probability ordered probit
 \(1\) \(2\)
 Presented-name fan $=1$ $-$0.039 $-$0.181
 ($-$4.16) ($-$5.99)
 Presented-name fan $=2$ $-$0.003 $-$0.020
 ($-$0.27) ($-$0.70)
 Joint test, fan $1$ $=$ fan $2$ $=0$: $F$ (1), $\chi^2$ (2) 10.42 38.01
 $p$-value $<$0.001 $<$0.001
 Observations 11,712 11,473
 Mean dep. var., fan 3 0.283 2.439
 ------------------------------------------------------------- ---------------------------- ----------------------------

 : The table reports estimates on lure trials, with indicators for the fan of the presented name and fan three as the omitted category. Column (1) is a linear probability model for a false-alarm indicator (rating of four or higher); column (2) is an ordered probit for the six-point confidence rating, with coefficients in units of the latent-index standard deviation. The joint test of the null that both fan coefficients are zero is an $F$-test in column (1) and a Wald $\chi^2$ test in column (2). Both columns include subject and cycle fixed effects. Trials with no response are coded as zero in column (1) and excluded from column (2). $t$-statistics (in parentheses) are based on standard errors clustered by subject.

**Discrimination.** Combining target and lure trials, discrimination also declines with target fan. We measure discrimination by the area under the receiver operating characteristic (ROC) curve, or AUC, computed separately for each subject at each fan level from that subject's ratings.[^18] Mean AUCs are $0.862$, $0.832$, and $0.823$ at fans one, two, and three, respectively. Discrimination is higher at fan one than at fan three \[$t=5.71$, $p<0.001$\], while fans two and three do not differ significantly \[$t=1.36$\]. The higher discrimination at fan one reflects both higher hit rates and lower false-alarm rates (Figure 7; Online Appendix B, Table B.5).

<figure id="fig:alarroc" data-latex-placement="!ht">
<img src="../experiment/figures/roc_curve" style="width:50.0%" />
<figcaption>We group trials by the fan of the name presented at test: the target name on target trials and the lure name on lure trials. Each curve plots hit rates against false-alarm rates as the recognition criterion moves from six to one. We pool trials across subjects to calculate the AUC for each fan level, shown in the legend. Online Appendix Table B.5 reports subject-level AUCs and tests of differences across fan levels. The dashed diagonal shows chance discrimination.</figcaption>
</figure>

**Model fit.** We fit the model in Section 4.2.3 to the hit and false-alarm rates in Figure 6. Lure pairs have a contextual similarity of zero, which multiplicative noise leaves unchanged, so without a further assumption the model predicts no false alarms. To account for false alarms, the model must generate non-zero inner products for non-studied pairs. We accomplish this by adding a constant background similarity $\kappa$ to every inner product. The constant captures associations that the model abstracts from, such as the initial associations $M_0$ and the list context shared by all faces and names studied together (Section 4.2.3). Shiffrin and colleagues take an analogous approach in their Search of Associative Memory (SAM) model (Raaijmakers and Shiffrin 1980; Kahana 1996). The constant $\kappa$ plays the role $\nu$ plays in Section 4.5, the strength of associations a stimulus carries into the experiment.

Fitting hits and false alarms also requires us to make assumptions about how subjects determine the criterion inner product separating 'yes' and 'no' responses. As target fan increases, the inner product of a target pair falls, and it becomes less likely to exceed the criterion. That is the basic model. Following prior studies of recognition memory (e.g., Brown et al. 1977; Hirshman 1995; Han and Dobbins 2008), we assume that subjects can adjust the criterion $c_f$ for the fact that discrimination becomes more difficult as fan increases. Such an adjustment is one explanation of the mirror effect (Kahana 2012, chap. 2), in which conditions that raise hit rates also lower false-alarm rates (Glanzer and Adams 1985; Glanzer et al. 1993). The subject lowers the criterion as the fan of the presented name rises, and this is what drives the rise in false alarms.

With these two additions, a subject recognizes a pair when $$
\left(\boldsymbol{x}_h\cdot\boldsymbol{x}_d+\kappa\right)e^{\tilde\epsilon} > c_f,\qquad
\tilde\epsilon\sim N(0,\sigma^2).
\tag{38}
$$ The contextual similarity of a target pair is $1/\sqrt f$ (see Equation 34), and a lure pair has contextual similarity zero. Let $$d'_f=\frac{\log\left(1/\sqrt f+\kappa\right)-\log\kappa}{\sigma}$$ denote the distance between the mean log similarities of targets and lures with a fan-$f$ name, measured in units of the noise standard deviation. This is the sensitivity index of signal detection theory (Stanislaw and Todorov 1999). Targets and lures are equally frequent at test. We place the criterion halfway between these means, where both are equally likely, and shift it by a common bias $b$, measured in the same units: $$\log c_f=\tfrac12\left[\log\!\left(1/\sqrt f+\kappa\right)+\log\kappa\right]+b\,\sigma.$$ This is the adjustment described above: as the fan of the presented name rises, the mean for targets falls, and the subject lowers the criterion by half as much. It adds one parameter, $b$, to the fit. The hit rate at fan $f$ is then $\Phi(d'_f/2-b)$ and the false-alarm rate is $\Phi(-d'_f/2-b)$.

To fit the model, we choose $\kappa$, $\sigma$, and $b$ to minimize the sum of squared percent errors between the data and model moments, as in Section 4.2.3. The six moments are the hit and false-alarm rates at each fan level. The estimates are $\kappa=0.028$, $\sigma=2.02$, and $b=-0.20$. The implied criteria are $0.114$, $0.096$, and $0.087$ at fans one, two, and three, respectively. Figure 6 plots the model fit as dashed lines. The model reproduces the decline in hit rates and the rise in false-alarm rates. It predicts hit rates of $0.862$, $0.843$, and $0.831$, compared with $0.874$, $0.838$, and $0.825$ in the data. It predicts false-alarm rates of $0.243$, $0.269$, and $0.286$, compared with $0.241$, $0.278$, and $0.280$ in the data. The model's values of $d'$ are $1.78$, $1.60$, and $1.52$ at fans one, two, and three. Because Equation 38 adds the same noise to every pair, the model assumes that targets and lures have equal variance. Fitting a signal detection model with unequal variances to each subject's confidence ratings, we find slopes of the $z$-transformed ROC curve that center on the value of one implied by equal variance \[geometric mean $1.02$, 95% interval $0.97$--$1.08$\]. For the data we measure discrimination by the AUC, which does not require this assumption (Figure 7). The dashed lines in Online Appendix Figure B.1 show the model's fan-one minus fan-three differences, $0.031$ for hits and $-0.043$ for false alarms.

Thus, the recognition rule of Equation 10, with the noise of Section 4.2.3, a common baseline, and a fan-dependent criterion, accounts for the experiment's hit and false-alarm rates.

### Summary

We ran an experiment in which we held the conditional probability of the target name (the hypothesis) given its face (the data) fixed at one while varying the number of faces associated with that name, i.e., target fan, $f$. By construction, the contextual similarity of a target pair equals $1/\sqrt{f}$ and therefore declines with target fan (see Figure 5). As the model predicts, recognition of studied name--face pairs also declines with target fan (see Figure 6). Target fan affects not only whether subjects recognize a target pair, but also how confidently they do so. Recognition improves over the study--test cycles: mean AUC and the hit rate increase monotonically, while the false-alarm rate decreases monotonically from cycle one through cycle six. Nevertheless, the target-fan effect on target hit rates persists (Online Appendix B), consistent with the model's explanation that the effect arises from the structure of the learned associations.

This manipulation of target fan reproduces the structure of the representativeness heuristic in Experiment 2. In the (Bordalo et al. 2021) experiment, blue words make blue a worse match for numbers without changing how often blue numbers are observed. Here, a name becomes less representative of a face as more faces are associated with it. The mechanism is the same in both settings: the hypothesis (color or name) retrieves additional contexts that the data (number or face) do not retrieve. Whereas (Bordalo et al. 2021) take the similarity function as a primitive, we derive it from a model of associative memory.

## Representativeness in lists of words 

(Bordalo et al. 2023) report results from an experiment (henceforth, Experiment 5) that asks people to estimate the fraction of animals in a word list in which the non-animal words either come from a single category (names) or belong to no common category. They find that subjects overestimate the share of animals on the list by 12.7 percentage points when the other words do not belong to a common category, and by 1 percentage point when the other words are names. The share of animals and the question are the same in the two treatments. We describe the design, then the qualitative predictions of the model, then its quantitative fit.

### Method 

In the experiment of (Bordalo et al. 2023), each subject sees a sequence of 40 words. In the first treatment, they see 16 animals and 24 names (the *names* treatment). In the second treatment, they see 16 animals and 24 words that do not belong to a common category, for example 'sled,' 'pure,' 'half,' and 'good' (the *heterogeneous* treatment). Subjects are then asked "Suppose the computer randomly chose a word from the words you just saw. What is the percent chance that it is..." and give one number for "an animal" and one for "anything else." After answering, subjects list words that they remember seeing.

The experiment has two further treatments, which we use in the quantitative results. In the *low-share* treatment, subjects see 8 animals and 32 names, and the question is the same. In the *partition* treatment, they see the list of the names treatment, in which half of the names are men's names and half are women's names, and state the percent chance of an animal, of a man's name, and of a woman's name.

### Qualitative predictions 

We now turn to our model. The question conditions on the list: the chosen word is one of the words that the subject just saw. The cue is 'List,' just as the cue is 'Number' in Section 4.2. The targets are 'Animal' and its alternative. The agent judges each target by its contextual similarity to the cue (see Model Summary). A target is a worse match when it retrieves contexts that the cue does not retrieve.

The agent views each word in its own context. A word has the feature 'List' and the feature of its category: 'Animal' for an animal, 'Name' and 'Man's name' or 'Woman's name' for a name, and 'Word' for every other word. To see how the model treats the two lists, consider four words: two animals, 'cat' and 'dog,' and two other words. In the names treatment the other words are 'Ann' and 'Bob.' In the heterogeneous treatment they are 'sled' and 'pure,' whose category is 'Word.' Before the experiment, the agent has met 'Word' once, in a context of its own. This context fills the first row of $M$, and the words of the list fill the rows below it. In the names treatment, $$
M = \begin{blockarray}{rccccc}
 & \sc List & \sc Animal & \sc Name & \sc Word & \cdots \\
\begin{block}{r[ccccc]}
 before: `Word' & 0 & 0 & 0 & 1 & \cdots \\
 `cat' & 1 & 1 & 0 & 0 & \cdots \\
 `dog' & 1 & 1 & 0 & 0 & \cdots \\
 `Ann' & 1 & 0 & 1 & 0 & \cdots \\
 `Bob' & 1 & 0 & 1 & 0 & \cdots \\
 & \vdots & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}
\tag{39}
$$ The row from before the experiment represents nonzero entries in $M_0$. It has a zero in the place of 'List,' because the list is new to the subject. The cue is the feature 'List,' which retrieves context $$\boldsymbol{x}_{\textsc{ List}}\equiv \frac{Mf_{\textsc{ List}}}{\norm{Mf_{\textsc{ List}}}} \propto
\begin{bmatrix} 0 \\ 1 \\ 1 \\ 1 \\ 1 \end{bmatrix}.$$ This is the first column of $M$, scaled so as to be norm 1. We show the entries of each retrieved context for the five rows of $M$ above. Targets are 'Animal' and 'Name': $$\boldsymbol{x}_{\textsc{ Animal}}\equiv \frac{Mf_{\textsc{ Animal}}}{\norm{Mf_{\textsc{ Animal}}}} \propto
\begin{bmatrix} 0 \\ 1 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\qquad
\boldsymbol{x}_{\textsc{ Name}}\equiv \frac{Mf_{\textsc{ Name}}}{\norm{Mf_{\textsc{ Name}}}} \propto
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 1 \\ 1 \end{bmatrix}.$$ Each target retrieves the contexts of its two words on the list. Note how $$\begin{array}{ccc}
 \boldsymbol{x}_{\textsc{ Animal}}\cdot \boldsymbol{x}_{\textsc{ List}}& = & \boldsymbol{x}_{\textsc{ Name}}\cdot \boldsymbol{x}_{\textsc{ List}}\\
 \mathrel{$=$}& & \mathrel{$=$}\\
 1/\sqrt{2} & & 1/\sqrt{2}
 \end{array}$$ The agent judges an animal and a name to be equally likely, as they are.

In the heterogeneous treatment, $$
M = \begin{blockarray}{rcccc}
 & \sc List & \sc Animal & \sc Word & \cdots \\
\begin{block}{r[cccc]}
 before: `Word' & 0 & 0 & 1 & \cdots \\
 `cat' & 1 & 1 & 0 & \cdots \\
 `dog' & 1 & 1 & 0 & \cdots \\
 `sled' & 1 & 0 & 1 & \cdots \\
 `pure' & 1 & 0 & 1 & \cdots \\
 & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}
\tag{40}
$$ 'List' again forms the cue. The alternative to 'Animal' is 'Word.' The retrieved contexts are $$\boldsymbol{x}_{\textsc{ List}}\propto
\begin{bmatrix} 0 \\ 1 \\ 1 \\ 1 \\ 1 \end{bmatrix},
\qquad
\boldsymbol{x}_{\textsc{ Animal}}\propto
\begin{bmatrix} 0 \\ 1 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\qquad
\boldsymbol{x}_{\textsc{ Word}}\equiv \frac{Mf_{\textsc{ Word}}}{\norm{Mf_{\textsc{ Word}}}} \propto
\begin{bmatrix} 1 \\ 0 \\ 0 \\ 1 \\ 1 \end{bmatrix}.$$ 'Animal' retrieves the same two contexts as in the names treatment. 'Word' retrieves the contexts of the two words on the list, and the context from before the experiment. Now $$\begin{array}{ccc}
 \boldsymbol{x}_{\textsc{ Animal}}\cdot \boldsymbol{x}_{\textsc{ List}}& > & \boldsymbol{x}_{\textsc{ Word}}\cdot \boldsymbol{x}_{\textsc{ List}}\\
 \mathrel{$=$}& & \mathrel{$=$}\\
 1/\sqrt{2} & & 1/\sqrt{3}
 \end{array}$$ Because the context of 'List' more closely resembles that of 'Animal,' the agent judges an animal to be more likely than its alternative, although the list has two of each. 'Name' retrieves contexts of the list alone, and 'Word' brings a context into the experiment. As in Section 3.1, each inner product is the number of contexts that the target shares with the cue, divided by the square root of the product of the numbers that each retrieves. With $M_0$ equal to zero, 'Word' retrieves two contexts, both of the list, and the model predicts the same judgment in the two treatments.

In the experiment, the list has 40 words, and we let the strength of the associations from before the experiment be a parameter. The feature 'Word' retrieves, through $M_0$, a context from before the experiment, with weight $\sqrt{\nu}$: $$
M_0 f_{\textsc{ Word}}= \sqrt{\nu}\, x^0, \qquad \norm{x^0} = 1,
\tag{41}
$$ where the context $x^0$ is orthogonal to the contexts of the experiment. A presentation during the experiment adds a context with weight one, so that $\nu$ is the strength of the associations that 'Word' carries into the experiment, in units of a single presentation; the example has $\nu = 1$. 'Word' is a far broader category than 'Animal' or 'Name,' and the agent has met it in many more contexts. For 'Animal' and 'Name' we keep $M_0$ at zero, as in the previous sections. The list is new to the subject, so that $M_0 f_{\textsc{ List}}= 0$.

Consider a target $h$ that retrieves the contexts of $n_h$ words on the list, each with weight one. By (8), it also retrieves contexts from before the experiment; let $\nu_h$ denote the sum of their squared weights. The inner product of the context that $h$ retrieves with the context that 'List' retrieves, each scaled to norm one, is $$
\boldsymbol{x}_h\cdot \boldsymbol{x}_{\textsc{ List}}= \frac{n_h}{\sqrt{(n_h + \nu_h)\,40}}.
\tag{42}
$$ Equation 42 is (16) with the contexts from before the experiment in the role of the decoy: $n_h$ takes the place of $P(h,d)$, and $\nu_h$ the place of $P(h,{-d})$. In the notation of Table 1, the cue is 'List,' the decoy is the set of contexts from before the experiment, and the targets are 'Animal' and its alternative. The ratio $n_h/(n_h + \nu_h)$ is the share of the target's retrieved context, in squared norm, that comes from the list. The cue fan is 40, and $n_h + \nu_h$ is the target fan: the contexts from before the experiment add to the fan of the target, as the blue words do in Experiment 2.

With $M_0$ equal to zero, $\nu_h = 0$, and (42) is $$
\boldsymbol{x}_h\cdot \boldsymbol{x}_{\textsc{ List}}= \sqrt{P(h)},
\tag{43}
$$ where $P(h) = n_h/40$ is the share of the words that belong to $h$. This is Theorem 1 with $P(d) = 1$ and $P(h,d) = P(h)$, because every word presents 'List.'

For 'Animal,' $n_h = 16$, and for 'Name,' $n_h = 24$; for both, $\nu_h = 0$. In the heterogeneous treatment, the alternative to 'Animal' is 'Word,' with $n_h = 24$ and $\nu_h = \nu$. The inner products are $$\begin{eqnarray}
\boldsymbol{x}_{\textsc{ Animal}}\cdot \boldsymbol{x}_{\textsc{ List}}& = & \sqrt{0.4} \\
\boldsymbol{x}_{\textsc{ Name}}\cdot \boldsymbol{x}_{\textsc{ List}}& = & \sqrt{0.6} \tag{44} \\
\boldsymbol{x}_{\textsc{ Word}}\cdot \boldsymbol{x}_{\textsc{ List}}& = & \sqrt{0.6}\,\sqrt{\frac{24}{24+\nu}}. 
\end{eqnarray}$$ 'Name' retrieves 24 contexts, all of the list. 'Word' retrieves 24 contexts of the list along with the context from before the experiment. In the names treatment, the agent correctly judges a name to be more likely than an animal. As in the example, 'Animal' is the same match to the list in the two treatments, and its alternative is a worse match in the heterogeneous treatment, for every $\nu > 0$. In the heterogeneous treatment, 'Animal' is the better match to the list if $$0.4 > 0.6\,\frac{24}{24+\nu},$$ namely if $\nu > 12$. The agent then judges an animal to be more likely than its alternative, as subjects in the heterogeneous treatment do.

<figure id="fig:conditions23" data-latex-placement="!htbp">

<figcaption>Each panel has the form of Figure 1. The number on a line is the number of items that pair the target with the cue. The number under a target is its contextual similarity to the cue, with the larger of the two in bold; the lower row uses <span class="math inline"><em>ν̂</em> = 16.6</span> (Section 4.5.3). Dotted lines show the contexts that a target retrieves in addition to those of the cue: the 25 blue words in the blue treatment of Experiment 2, and the contexts of ‘Word’ from before the experiment. The 25 gray shapes are associated with neither target.</figcaption>
</figure>

Figure 8 shows the two treatments in the form of Figure 1, beside the two treatments of Experiment 2. The mechanism is the same in the two experiments. In Experiment 2, the context retrieved by 'Blue' contains the contexts of the blue words, and these pull it away from the context retrieved by 'Number.' Here, the context retrieved by 'Word' contains the contexts in which the subject encountered words before the experiment, and these pull it away from the context retrieved by 'List.' In Experiment 2, the gray treatment removes the additional contexts from the target. Here, the names treatment does so: every context that 'Name' retrieves is a context of the list.

The assumption (41) has a counterpart in models of recognition memory. In the model of (Jin et al. 2024), the context retrieved by a studied item combines the context of the study list with a component that the item carries into the experiment. (Dennis and Humphreys 2001) propose a model of recognition in which the contexts in which a test word has previously appeared interfere with the judgment of whether it was on the study list, and show that the model accounts for the effect of word frequency on recognition.

### Quantitative results 

Subjects in this experiment state probabilities. As in Section 3.3, we map contextual similarity into a stated probability through the Luce choice rule (22), with $F(x) = x^\eta$. With $M_0$ equal to zero, (43) implies that the stated odds of two categories $h$ and $h'$ are $$
\frac{\Phat(h|d)}{\Phat(h'|d)} = \Big(\frac{P(h)}{P(h')}\Big)^{\eta/2}.
\tag{45}
$$ Stated probabilities equal the shares on the list when $\eta = 2$. When $\eta < 2$, stated probabilities lie closer to one another than the shares do. With two categories, the stated probabilities are then closer to 50% than the shares on the list, and the exponent $\eta$ captures this tendency.

In the low-share and partition treatments, as in the names treatment, the targets are 'Animal' and categories of names, for which $M_0$ is zero. We estimate $\eta$ and $\nu$ by minimizing the distance between the mean stated probabilities in the four treatments and those of the model, which follow from (22) and (42), with the criterion of Section 4.2.3. This procedure gives $$\hat{\eta} = 1.78, \qquad \hat{\nu} = 16.6.$$ Table 5 reports the results.

+:--------------+:--------:+:----:+:-:+:---------:+:---------:+
| | | | | Model |
+---------------+----------+------+---+-----------+-----------+
| | Share of | | | | $\nu$ |
+---------------+----------+------+---+-----------+-----------+
| Treatment | animals | Data | | $\nu = 0$ | estimated |
+---------------+----------+------+---+-----------+-----------+
| Names | 40 | 41 | | 41.1 | 41.1 |
+---------------+----------+------+---+-----------+-----------+
| Heterogeneous | 40 | 52.7 | | 41.1 | 52.7 |
+---------------+----------+------+---+-----------+-----------+
| Low-share | 20 | 22.5 | | 22.5 | 22.5 |
+---------------+----------+------+---+-----------+-----------+
| Partition | 40 | 38.9 | | 39.3 | 39.3 |
+---------------+----------+------+---+-----------+-----------+
| $\eta$ | | | | 1.78 | 1.78 |
+---------------+----------+------+---+-----------+-----------+
| $\nu$ | | | | 0 | 16.6 |
+---------------+----------+------+---+-----------+-----------+

: The table reports the mean stated probability of an animal, in percent. The data are the share of animals plus the mean overestimate that (Bordalo et al. 2023) report, which is 2.5 percentage points in the low-share treatment; in the partition treatment, they report a stated probability 2.1 percentage points below that of the names treatment. In the first model column, $\eta$ is estimated from the names, low-share, and partition treatments. In the second, $\eta$ and $\nu$ are estimated from all four treatments.

With $M_0$ equal to zero, a single parameter accounts for the names, low-share, and partition treatments. In these three treatments, contextual similarity is a function of the shares alone, and the estimate of $\eta$ describes the response rule. With this estimate, however, the model predicts a stated probability of 41.1% in the heterogeneous treatment, the same as in the names treatment, compared with 52.7% in the data. With $\nu$ estimated, the model accounts for all four treatments. The heterogeneous treatment identifies $\nu$: 'Word' is a target in that treatment alone, so that the estimate of $\nu$ matches the model to the data there, and the other three treatments do not depend on it. At $\hat{\nu}$, 59% of the context retrieved by 'Word' comes from the list.

The estimate of $\nu$ indicates when the assumption that $M_0$ equals zero matters. When 'Animal' and the categories of names carry a strength of their own, the estimate of that strength is zero, and the other estimates are unchanged. By contrast, the associations that the agent brings to the experiment matter for 'Word,' a category that the agent has met in many contexts before the experiment.

# Discussion of related models 

This section describes why we use associative recognition to explain the representativeness heuristic, and how our approach compares with existing ones.

One existing approach is to directly adjust the agent's probability function. Building on (Gennaioli and Shleifer 2010) and (Bordalo et al. 2016), (Bordalo et al. 2021) specify a reduced-form model with the ability to capture deviations from Bayesian updating. They define a similarity function $S(d,h)$, to which they apply a Luce choice rule (see Section 3.3) to determine the subjective probability:[^19] $$
\Pti(h|d) = \frac{e^{S(d,h)}}{e^{S(d,h)} + e^{S(d,{-h})}},
\tag{46}
$$ where $$
S(d,h) = \alpha f(P(d,h)) - \gamma f(P(-d,h)),
\tag{47}
$$ and where $f$ is an increasing function, parameterized by $f(x) =
\log (c +x)$ for a constant $c$. Under this parameterization, the model captures Bayesian inference when $\alpha = 1$ and $\gamma = c =
0$. Note that in this model, by construction, the likelihood assessments increase in $P(h|d)$ (which is necessary for basic plausibility) and decrease in $P(h|{-d})$ (without which the model would ultimately resemble a Bayesian one). (Bordalo et al. 2021) fit this model to the experiments in Section 4.2, and show it can account for the data. The reason that both the Bordalo et al. (2021) and our model account for the same data is the presence of the term $P(h|{-d})$ in the agent's probability assessment.

The disadvantage of this reduced-form approach is that representativeness becomes a free parameter, which may capture intuition, but does not shed light on the underlying mechanism. Specifically, it does not answer the question of why $P(h|{-d})$ enters the probability assessment of $P(h|d)$, which is the puzzle implicit in the original work of (Kahneman and Tversky 1973). Also, without a cognitive foundation, representativeness cannot be connected with other work in cognitive economics, or in memory theory. The need for the mechanism by which $P(h|{-d})$ enters, and the need to connect representativeness with other phenomena, motivate our approach.

A second approach stems from sampling theory. (Bordalo et al. 2020) propose a model in which the agent recalls the quality $q^n(\kappa)$ of a good in response to a cue $\kappa$, where $$
q^n(\kappa) = \int q \, w(e,\kappa) \, dF(e)
\tag{48}
$$ and $$
w(e,\kappa) = \frac{S(e,\kappa)}{\int S(\tilde{e},\kappa) \, dF(\tilde{e})}.
\tag{49}
$$ Here $e = (q,p,c)$ is an experience of the good, with quality $q$ and price $p$ in context $c$, $F$ is the distribution of experiences in memory, and $S(e,\kappa)$ is the similarity between an experience and the cue, which decreases in the distance between them along the attributes that define the cue. In the (Wachter and Kahana 2024) model, context cues features through the memory matrix. In the notation of Section 3.1, context $x$ retrieves features in proportion to $$
M_n^\top x = M_0^\top x + \sum^n_{i = 1} f_i \, (x_i^\top x),
\tag{50}
$$ and the retrieved features form the probability distribution for the agent's expectations.

This sampling approach captures cue dependence and competition, the latter because any additional memory implies lower weights on others. However, consider its implications for the experiment of Section 4.2. In the model of (Bordalo et al. 2020), the cue 'Number' evokes blue and orange numbers in proportion to their frequency in the experiment. Blue and orange numbers are equally similar to the cue 'Number,' as are blue words and gray shapes. There is no role for target fan, or equivalently $P(h,-d)$. Hence there is no representativeness. The model of Wachter and Kahana (2024) faces the same challenge. The feature 'Number' evokes the contexts in which numbers were experienced, by (8), and this retrieved context brings the numbers back to mind: by (50), with $M_0$ equal to zero, $$
M^\top \boldsymbol{x}_{\textsc{ Number}}\propto 25\,f_{\textsc{ Number}}+ 15\,f_{\textsc{ Blue}}+ 10\,f_{\textsc{ Orange}}.
\tag{51}
$$ The retrieved features are those of the 25 numbers, with orange and blue in the ratio 10 to 15; the contexts of the words, and of the shapes in the gray treatment, are orthogonal to $\boldsymbol{x}_{\textsc{ Number}}$. Under both approaches, blue is recalled as the more likely color, in the gray treatment and in the blue treatment.

(Bordalo et al. 2023) present a sampling model that exhibits representativeness. The agent makes a fixed number, $T$, of draws with replacement from each hypothesis according to the rule $$
r(e,h) = \frac{S(e,h)}{\sum_{u \in E} S(u,h)}.
\tag{52}
$$ $S(e,h)$ is the average similarity between $e$ and the experiences that are instances of $h$, and the similarity between two experiences falls by a factor of $\delta$ for each feature on which they differ. Cued by an orange number, a blue number differs in one feature (color) and a blue word in two (color and kind). Cued by a blue number, an orange number and a blue word each differ in one feature. The agent counts the number of successes, and estimates the odds of one hypothesis against another as the ratio of the counts. The probability that a single draw returns a given orange number is $1/(10 + 15\delta + 25\delta^2)$, and a given blue number, $1/(15+35\delta)$. Given $T$ trials and the data frequencies, the expected numbers of successful recalls are $Tr_O$ orange and $Tr_B$ blue, where $$
r_O = \frac{10}{10 + 15\delta + 25\delta^2}, \qquad
r_B = \frac{15}{15 + 35\delta},
\tag{53}
$$ and, as $T$ grows, the estimated odds of orange against blue converge: $$
\frac{\hat{\pi}(\textsc{ Orange})}{\hat{\pi}(\textsc{ Blue})} \to \frac{r_O}{r_B}
= 
\frac{10}{15}\cdot\frac{15 + 35\delta}{10 + 15\delta + 25\delta^2}.
\tag{54}
$$ The second factor exceeds one for every $\delta < 1$, so orange is overestimated, and it exceeds $3/2$ when $0 < \delta < 1/3$, so that orange is judged the more likely color.

Why does this model produce representativeness? First note that the hypothesis in (52) plays the role of the cue in (49). If, instead, the cue were 'Number' as opposed to 'Blue number,' then there would be a $1/(25 + 25\delta)$ chance of recalling any specific number, regardless of color. On average $10T/(25 + 25\delta)$ orange numbers would be recalled and $15T/(25 + 25\delta)$ blue numbers, and the estimated odds of orange against blue would be $10/15$, the true odds. Thus the first difference is the choice of cue, the color together with the type ('Blue number' and 'Orange number'), along with the decision that there are two *separate* sampling events, rather than one.

The second difference is that the subject is assumed to make the same number of draws from each hypothesis. This assumption is crucial. If the agent made $T_O$ draws from orange and $T_B$ from blue, then the estimated odds would converge to $\frac{T_O}{T_B}\frac{r_O}{r_B}$, and the differences in $r$ could be undone by a different $T$. These two differences turn competition, a lower chance of recalling any one item, into interference, a lower number of items recalled, and hence representativeness. They imply that the larger denominator for blue numbers, $15 + 35\delta$, versus $10 + 15\delta + 25\delta^2$ for orange numbers, raises the share of orange numbers among the numbers recalled, and when $\delta < 1/3$ more orange numbers are recalled than blue.

The field of human memory has devoted extensive research to the question of sampling and its implications for total recall rates. Total recall increases with both list length and presentation time per item, but even controlling for total study time (list length $\times$ presentation time), longer lists lead to greater total recall (Roberts 1972). The standard interpretation of this result is that subjects can take more draws when searching through a larger set of items (see also Kahana (2012, sec. 6.1.1)). However, the greater number of recalled items for a longer list could also arise from a reduced tendency to draw already recalled items, and the model of (Shiffrin 1970) assumes a fixed number of draws, the same for every list.

Online Appendix A tests a fixed number of draws against extensive published data on free recall. In (Pazdera and Kahana 2023), where subjects have the same 60 seconds to recall lists of 12 and of 24 words, a fixed number of draws predicts between 36% and 48% of the gain in recall from the longer list, and between 49% and 70% when the number of draws varies freely across subjects and lists. Subjects produce far fewer repeats than the sampling model requires, even when instructed to say every word that comes to mind, as in externalized free recall (Zaromb et al. 2006; Kahana et al. 2024). The model also fails to account for the rate at which the time between successive recalls grows as recall proceeds.

(Raaijmakers and Shiffrin 1981) replace the fixed number with a rule under which the subject stops after a set number of failed draws, and fit the resulting model, SAM, to the (Roberts 1972) data. They argue that because subjects typically stop recalling before the time allowed is up, the stopping time is under the subject's control. Since then, (Harbison et al. 2009) showed that a rule based on the number of failed draws matches how long subjects search, and (Miller et al. 2012) showed that recall is more likely to end after a repeat or an intrusion than after a correct response. These findings are not compatible with a fixed-$T$ assumption. (Bordalo et al. 2023) acknowledge that the agent has control over $T$, but they assume that when comparing two hypotheses, the agent uses the same $T$. If, however, the agent has control, why not apply that control in the two separate recall processes, to potentially recall more blue numbers?

More broadly, leaning on a fixed number of draws creates basic problems for the theory of search. A large literature, see for example, (Wald 1947), and more recently (Bogacz et al. 2006), shows that incentivized agents will continue to search for information if they believe that it is to be found and is useful. A sampling model can have representativeness, or it can have the decision theory of search; it cannot have both.

A similar objection applies to the MINERVA-DM model (Dougherty et al. 1999). That model addresses the representativeness heuristic (for example, in the case of Tom W.), by asserting that first agents consider the various hypotheses (majors), and then evaluate memory for whether someone like Tom W. matches those majors. This assertion is based on the idea that the description of Tom W. is complicated, whereas majors are simple. A second piece of the argument is that once the instances of Tom W. are determined, the agent divides by all the observations of each major. The first step is not tenable in the (Bordalo et al. 2021) setting. The second step, if one were to establish a cognitive foundation, might be justifiable based on the fixed-$T$ sample idea. However, as described above, a stopping rule based on recall behavior is not compatible with a fixed $T$.

This discussion shows that sampling models face an uphill battle when encountering representativeness. The advantage of a memory perspective is that it takes intuitive concepts like competition, interference, and representativeness, and puts them on a more rigorous basis. Our linking of probability judgments to recognition, and hence to contextual similarity, allows representativeness to find a home within the broader context of decision theory, which a reduced-form approach, or one that does not allow control over the sampling decision, does not.

An important antecedent to our model is that of (Bhatia 2017). Bhatia (2017) represents the question in a judgment problem and each of its possible responses as vectors, built from vector representations of words that are trained on the co-occurrence of words in large bodies of text. The association between the question and a response is the cosine similarity of the two vectors, and the response with the strongest association is the one most likely to be selected. He shows that these associations predict responses in a range of judgment problems, including the conjunction fallacy of (Tversky and Kahneman 1983). In our model, the judgment is also a cosine similarity between two vectors, the contexts retrieved by the cue and by the target. These contexts are determined by the pairs that the agent has experienced, so that the model applies to associations formed within an experiment, such as that of (Bordalo et al. 2021).

Our approach has been to link probability judgments to a recognition task -- and specifically associative recognition. Depending on the target and cue fan, associative recognition can exhibit representativeness -- as Experiment 4 shows. This still leaves open the question of why one should consider probability judgment more akin to recognition than to recall. Imagine an agent attempting to assess a probability by recalling actual instances. Initially, each instance takes 1--2 seconds, but the time quickly lengthens as items become more difficult to retrieve, reaching 6 to 11 seconds between the last recalled items (Online Appendix A). Eventually subjects stop: given 160 seconds to recall a list of 40 words, the subjects of (Roberts 1972) recall between 8 items (when presented at a fast rate) and 24 items (when presented at a slow rate). A single judgment in associative recognition takes around two seconds (Nobel and Shiffrin 2001) and reflects similarities computed across many instances in memory ([Pantelis et al.] 2008). Associative recognition thus offers a highly efficient tool for probing contingencies in memory. In the probability judgment tasks presented in this paper: Tom W., orange and blue numbers, and the jazz-playing accountant, there is little evidence that the subjects recall instances.

# Applications to financial markets 

This section develops potential financial market applications of the preceding theory. In each of these applications, prices can depart from fundamental value because of the degree of similarity between a cue and a target. An asset that should have a high price has a low one, because of an irrelevant decoy characteristic -- one that may not be negative, but that renders the asset not as good a match to the decision cue as an alternative. This is not the same as over-reaction, or, as Section 5 describes, competition or simple cue dependence. Those would cause an agent to make a decision that places too much weight on information from the cue. In these instances, the agent inadvertently considers information that is not relevant at all. Our aim with these sections is to show the potential reach of the theory, not to claim that representativeness is the primary reason why assets are mispriced.

## The cross-section of stock returns and excess volatility 

Representativeness speaks to two long-standing quantitative puzzles in finance: the value premium and excess volatility.

#### The cross-section of stock returns.

One of the most striking empirical facts in finance is the outperformance of value stocks, namely stocks with book-to-market ratios that are relatively high, relative to growth stocks, namely stocks with low book-to-market ratios (Fama and French 1992; Barberis et al. 1998). Standard finance theory would attribute this difference to a difference in risk. Conventional risk measures, however, do not appear to differ along the book-to-market dimension (Lettau and Wachter 2007). The field continues to seek risk-based explanations, but so far an explanation that (1) accounts for different expected returns while not (2) implying greater risk along conventional measures has proven elusive.

An alternative explanation posits that growth stocks exhibit low returns because they are overpriced. This raises the question of what kind of cognitive bias would survive the financial incentives needed to overcome this well-publicized anomaly. The representativeness heuristic, which is "almost right," is a candidate for an explanation. In fact, in an early economic application of the representativeness heuristic, (La Porta 1996) sorts companies based on analysts' expectations, and specifically on the "long-term growth" (LTG) measure of the $\textsc{I/B/E/S}$ (Institutional Brokers' Estimate System) dataset.[^20] He finds that stocks with high long-term growth forecasts exhibit underperformance that is unexplained by standard risk metrics, a result that (Bordalo et al. 2019) replicate in more recent data. To explicitly connect this bias to the value premium, (Guo and Wachter 2025) sort stocks according to book-to-market ratios, the traditional metric to determine value and growth. They show that growth companies tend to have higher future growth forecasts, not just as measured by LTG but also as measured over the next several years. They also show that while all projections are upward-biased, this is especially true of growth companies. Here, we show how our framework can account for these findings.

Let $\Omega$ denote the population of firms. Each firm $i\in\Omega$ has an expected annual growth rate of earnings $\lambda_i\in\{\lambda_\ell,\lambda_\calh\}$, where $\lambda_\ell<\lambda_\calh$. Let $G_{iT}$ denote average past growth for firm $i$, categorized as either high ($G_{iT}\in\mathcal{G}_\calh\equiv d$) or low ($G_{iT}\in\mathcal{G}_\ell\equiv {-d}$). Analysts observe each firm and encode the pair $\{G_{iT},\lambda_i\}$ in the same context, forming the memory matrix $M$.[^21] We are in the setting of Theorem 1. The cue is past growth $\calG_\calh$; the targets are $\lambda_\calh$ and $\lambda_\ell$. The agent judges a high-past-growth firm to be high-growth if $$\boldsymbol{x}_{\lambda_\calh}\cdot\boldsymbol{x}_{\calG_\calh} = \frac{P(\lambda_\calh,G\in\mathcal{G}_\calh)}{\sqrt{P(\lambda_\calh)}}
> \frac{P(\lambda_\ell,G\in\mathcal{G}_\calh)}{\sqrt{P(\lambda_\ell)}} = \boldsymbol{x}_{\lambda_\ell}\cdot\boldsymbol{x}_{\calG_\calh},$$ which is more likely when high-growth firms are rare. Table 6 maps this problem into the settings of Theorem 1 and Section 4.2.2. As in these previous results, the difficulty for the decision maker (in this case the analyst or investor) lies with $P(-h,d)$, or rather with the low value of $\boldsymbol{x}_{\lambda_{\ell}}\cdot\boldsymbol{x}_{\calG_\calh}$. The sample is not biased: There are $\calG_\calh$ firms with $\lambda_\ell$. The problem is that there are also so many $\calG_\ell$ firms with $\lambda_\ell$. This makes it difficult to recall the $\calG_\calh$ firms with $\lambda_\ell$.

The analyst then determines long-term growth as either $\lam_\ell$ or $\lam_\calh$ according to which is a better match with the context retrieved by $\calG_i$. Alternatively, the analyst might form a probability weighting as described in Section 3.3, in which case firms that resemble high-growth firms have a weight of greater than 50% on $\lam_\calh$. If investors also are subject to this bias, they will bid up the price of these firms, leading them to have higher market-to-book and price-earnings ratios. The probability of a firm being assigned to a high-growth category is equal to $P(\calG_\calh)$. The subset of these firms for which $\lam_i = \lam_\ell$ will be assigned the incorrect (higher) growth forecast and will receive a higher valuation. As more data arrives and $P(\lam_\calh|\calG_\calh)\to 0$ or $1$ (Theorem 3), the agents will recognize low-growth firms for what they are, and realized stock returns will tend to be predictably lower for firms which ex ante were expected to have higher long-term growth rates. The model thus explains (1) the relation between past growth and future expected growth in the LTG data, as well as in the short-run expectations data; (2) the disappointing subsequent earnings of such firms; (3) the underperformance of high LTG firms in terms of returns; and (4) the underperformance of firms with high market-to-book or price-earnings ratios.

 ----------------- -- ---------------- -- ----------------------- -- --------------------------------- -- --------------------------------------- -- --
 Role in Theorem 1 Bordalo et al. (2021) Earnings Recession 
 cognitive model notation experiment expectation Forecasting 
 Cue $d$ Number High past growth $\calG_\calh$ Recession indicators $\calG_\calr$ 
 Decoy $-d$ Word Low past growth $\calG_\ell$ Normal-times indicators $\calG_\caln$ 
 Target 1 $h$ Orange High future growth $\lam_\calh$ Recession $z_{t+1}=1$ 
 Target 2 $-h$ Blue Low future growth $\lam_\ell$ Normal times $z_{t+1}=0$ 
 ----------------- -- ---------------- -- ----------------------- -- --------------------------------- -- --------------------------------------- -- --

 : Mapping between cognitive model and economic forecasts

#### Excess volatility.

Stock prices, investment, and unemployment all exhibit volatility that rational-expectations models struggle to match (Campbell and Shiller 1988; Gourio 2012; Hall 2017). Our framework offers an account. Models of stock market valuation, as well as investment, and unemployment (which stems from the decisions of firms to invest in hiring workers), have as a state variable a forecast for the future distribution of profitability.[^22] When profit opportunities are more favorable, valuations are higher, and firms have the incentive to invest both in physical capital and in hiring.[^23]

Let $z_t\in\{0,1\}$ indicate a recession and let $\calG_t\in\{\calG_\calr,\calG_\caln\}$ summarize current economic indicators. As above, agents encode indicator--outcome pairs $(\calG_t,z_{t+1})$ in their memory matrix and judge the likelihood of a recession by comparing $\boldsymbol{x}_{\calG_t}\cdot\boldsymbol{x}_\calr$ with $\boldsymbol{x}_{\calG_t}\cdot\boldsymbol{x}_{\caln}$. The difficulty is that economic growth is by and large unpredictable. Both $\calG_t= \calG_\calr$ and $\calG_t = \calG_\caln$ are usually associated in the data with normal times $z_{t+1} = 0$. However, occasionally $\calG_t = \calG_\calr$ is associated with $z_{t+1} =
1$. Even though a Kalman filter would infer a low probability of recession from $\calG_t = \calG_\calr$, agents are nonetheless reminded of a recession because it evokes the recession context.

These beliefs then filter through the economy. In forecasting a recession, agents lower their valuation of the stock market (Guo and Wachter 2025).[^24] Firms reduce hiring and capital expenditures. This generates volatile employment and investment that is correlated with stock prices. However, when the actual recession is not realized, stock valuations rise on surprisingly good earnings news. Investment and hiring, however, are more volatile than under rational inference, and, if the response is sufficiently strong, could create a self-fulfilling prophecy, especially if the belief regarding a recession or worse propagates through the economy.

## Negative stub values 

(Lamont and Thaler 2003) document cases in which the market values a parent company at less than its stake in a publicly traded subsidiary, so that the parent's remaining assets have a negative implied value. The most prominent case is that of 3Com and Palm. On March 2, 2000, 3Com sold part of Palm in an initial public offering. It kept 95% of the shares and announced that it would distribute them to its own shareholders, about 1.5 shares of Palm for each share of 3Com. A share of 3Com was therefore worth at least that many shares of Palm. Palm closed its first day of trading at \$95.06, which put a floor of about \$145 under the price of 3Com; 3Com closed at \$81.81. The "stub value," the value that the market placed on the rest of 3Com, was $-\$63$ per share. Investors were willing to pay more to own Palm directly than to own Palm embedded in 3Com.

 ----------------- -- ---------------- -- ----------------------- -- ----------------- -- ------------- -- --
 Role in Theorem 1 Bordalo et al. (2021) Negative Demand for 
 cognitive model notation experiment stub values safe assets 
 Cue $d$ Number New economy Savings 
 Decoy $-d$ Word Legacy business Speculation 
 Target 1 $h$ Orange Palm Bonds 
 Target 2 $-h$ Blue 3Com Stocks 
 ----------------- -- ---------------- -- ----------------------- -- ----------------- -- ------------- -- --

 : Mapping between cognitive model and asset valuations

In March 2000, investors sought assets that would pay off in the "new economy." The new economy is the feature that forms the cue. There is also a feature for 3Com's legacy networking business, a feature for 3Com, and a feature for Palm. For concreteness, assume that the investor has three experiences: one of 3Com in the new economy, one of Palm in the new economy, and one of 3Com's legacy business. These are the feature vectors of the example in Section 3.1, with the features renamed as in Table 7, and the memory matrix is that of (11): $$M = \begin{blockarray}{rccccc}
 & \textsc{ New economy} & \textsc{ Legacy} & \textsc{ 3Com} & \textsc{ Palm} & \cdots \\
\begin{block}{r[ccccc]}
 3Com in the new economy & 1 & 0 & 1 & 0 & \cdots \\
 Palm in the new economy & 1 & 0 & 0 & 1 & \cdots \\
 3Com's legacy business & 0 & 1 & 1 & 0 & \cdots \\
 & \vdots & \vdots & \vdots & \vdots & \ddots \\
\end{block}
\end{blockarray}$$ The cue, $d$, retrieves the contexts of the first two experiences. The targets are 'Palm,' which retrieves the context of the second, and '3Com,' which retrieves the contexts of the first and the third. As in Section 3.1, $$\boldsymbol{x}_{\textsc{ New}}\cdot\boldsymbol{x}_{\textsc{ Palm}}
= \frac{1}{\sqrt{2}}
\; > \;
\boldsymbol{x}_{\textsc{ New}}\cdot\boldsymbol{x}_{\textsc{ 3Com}}
= \frac{1}{2}.$$ Each inner product is the number of contexts that the two features share, divided by the square root of the product of the numbers that each retrieves. Palm and 3Com each share one context with the new economy; 3Com retrieves a second context, that of its legacy business, which the cue does not retrieve. The match of Palm with the cue is therefore the greater. This ranking readily generalizes to additional experiences, and beyond this particular example to other cases of negative stub values where a focused subsidiary matching what investors seek is carved out of a diversified parent. Thus investors tend to forget that 3Com also pays off in the new economy and pay more for Palm.

This example highlights an important difference between a recognition memory theory of financial decisions and one based on probability distortions. Negative stub values violate the law of one price, and thus cannot be explained by any probability measure. Negative stub values are thus in tension with probabilistic models, much as the conjunction fallacy is.

One might consider, however, a related explanation, that of cue dependence. If Palm were mentioned more often with regard to the new economy than 3Com, simple cue dependence would bring Palm to mind more often. While we are not ruling out this explanation, the advantage of representativeness is that it is robust to Palm being referred to as a 3Com subsidiary.

## The demand for safe assets 

Three related facts concern the demand for safe assets. First, savings flow into bonds rather than stocks on a scale that is difficult to reconcile with the equity premium. Second, safe assets appear to play a special role in the financial system, commanding a premium beyond their cash flows (Krishnamurthy and Vissing-Jorgensen 2012). Third, the global increase in desired saving---the "savings glut"---flowed into safe assets rather than stocks: riskless rates declined for three decades while stock valuations did not respond commensurately (Miller et al. 2026). (Gormsen and Lazarus 2026) find that only a fraction of the decline in rates passed through to equity valuations; ([ van Binsbergen] 2026) shows that bond portfolios matched to the duration of the market's dividends have performed as well as their stock counterparts. Using inflation-indexed bonds, (Polk and Vuolteenaho 2026) find that the premium of stocks over bonds of matching duration is less than half the premium over bills, in the United States and the United Kingdom. In a frictionless model, an increase in desired saving is an increase in the discount factor, which drives up the prices of stocks and bonds alike.[^25]

Assume an agent encounters a reminder of the need to save. Unexpected funds might appear in the present, or the need for funds in the future might present itself. The agent could be as small as a household, or as large as a sovereign nation. Economically, bonds and stocks both are savings vehicles: the same discount factor drives the pricing of both. While it is true that stocks present risk, that does not answer the question raised by the previous paragraph: why would an increased desire to save not affect both equally? Increased risk aversion cannot explain this, as that too leads to an increased desire to save.[^26] In the investor's experience, bonds appear together with savings. Stocks appear together with savings too, and they also appear together with speculation.

This problem can be mapped into Experiment 2 (Table 7). Savings is the cue and plays the role of 'Number,' bonds the role of orange, and stocks the role of blue; the occasions on which stocks appear together with speculation play the role of the blue words. In the blue treatment of that experiment, more numbers are blue than orange, and yet orange is the better match to 'Number,' with a contextual similarity of 0.63 against 0.47, because 'Blue' also retrieves the contexts of the blue words (Section 4.2.2). In the gray treatment, which has no blue words, blue is the better match, with 0.77 against 0.63. In the same way, bonds are the better match to savings, even if stocks appear together with savings more often than bonds do, because stocks also retrieve the contexts in which they appear together with speculation. Bonds appear together with savings and with nothing else: they are the pure match for the cue. Stocks' association with speculation dilutes their match, even though a diversified stock portfolio also preserves capital, and over long horizons has historically done so at higher returns. Investors struggle to remember stocks in the context of savings. The wider the set of speculative associations, the weaker the match between stocks and the cue.

A flow of savings therefore concentrates in the assets that are the pure match for the cue. This explains why a savings glut need not translate into a stock market boom. Rather than saving because of an increased discount factor, which drives up the prices of both stocks and bonds, agents choose what is the "better" vehicle for savings, making the price of safe assets artificially high and their return low.

# Conclusion 

This paper provides a cognitive foundation for Kahneman and Tversky's representativeness heuristic based on associative principles of memory. While apparently probabilistic in nature, the questions posed by the Kahneman and Tversky experiments ask whether two traits belong together, which is the question of associative recognition. Thus, they are amenable to the tools of associative memory and, in particular, of retrieved context. Whether or not items are experienced under the same context governs whether the agent or subject views such items as similar, and ultimately drives likelihood judgments.

The associative memory approach leads to a theory of inference that is highly non-Bayesian but also tightly disciplined: the agent's ranking of hypotheses follows from the frequencies that the agent has observed (Theorem 1). We build on the foundational work of (Bordalo et al. 2016) and (Bordalo et al. 2021) to show that our model can not only explain the qualitative and narrative-based Kahneman and Tversky results, but also provide a quantitative fit to the experimental results obtained in a controlled setting. We build on a previous model of the paired associates (specifically associative recognition) task (Jin et al. 2024). Indeed, offering a unified explanation of such seemingly disparate paradigms as paired associates and representativeness is part of the appeal of our approach.

The reason that contextual retrieval is able to explain the representativeness heuristic is that it naturally provides a role for observations in which targets co-occur with decoys. In the experiment of (Bordalo et al. 2021), blue words make blue a worse match for numbers without changing how often blue numbers are observed. The blue words erode contextual similarity, even though they have no role in Bayesian reasoning. At the same time, the judgment has a kernel of truth: the data do favor the hypothesis. The mechanism is thus "almost right," and is challenging to correct with conscious effort.

In the experiments on representativeness, the theory reduces to an equation in the frequencies that the subject has observed. What carries to a new setting is the theory. For a conjunction of two hypotheses, the equation alone need not produce the conjunction fallacy; the theory does, because a composite representation brings to mind the associations of both hypotheses. For a memory experiment that asks no question about probability, the theory predicts that recognition of a studied name--face pair declines as the name is paired with more faces, which we find. For lists of words, it accounts for the finding of (Bordalo et al. 2023) that subjects overestimate the share of animals when the other words share no category: the alternative to 'Animal' is then 'Word,' which brings to mind contexts from outside the list. For asset prices, it offers an account of negative stub values in equity carve-outs, which violate the law of one price and cannot be explained by any probability measure. We also propose applications to the demand for safe assets, the value premium, and excess volatility.

While highly tractable, the model abstracts from essential principles of memory, such as recency and temporal contiguity. Because contexts are orthogonal, order plays no role in the model, though (Yearsley and Trueblood 2018) show its importance in judgments of likelihood. A context that drifts, as in (Howard and Kahana 2002), and the encoding of the subject's own judgments (Wachter and Kahana 2024; Mullainathan 2002) would each produce effects of order. Re-introducing these memory features will eventually be important in producing a unified theory. It remains open whether there are representativeness-like effects within recall. A contextual gate of the kind used by (Lohnas et al. 2015) is one way they could arise.

Finally, while the representativeness heuristic leads to systematic errors in probability judgment, it may serve an adaptive function. The notion of a heuristic offers something important: it reflects an underlying tradeoff. A judgment by recognition takes around two seconds and draws on many instances in memory, where recalling those instances takes longer with each one (Section 5). The examples presented here involve asymmetric associations. It may be that in cases where associations are more symmetric, the heuristic does not face these problems and may have advantages in computability. Further work could also elucidate these advantages.

**Appendix**

# Proofs 

*Proof of Theorem 1.* It follows from (6) with $M_0$ zero and the features definition (15) that, when cued by $f_\mathcal{j}, \mathcal{j}\in
H \cup D$, $$\boldsymbol{x}_{\mathcal{j}} \propto M f_\mathcal{j}\propto \sum_{i = 1}^n x_i\mathbb{1}_{f_{i}^\top
 f_\mathcal{j}= 1},$$ where $x_i$ is context as of time $i$. For a given $\mathcal{j}$, there are $\#\{i : f_{i}^\top
 f_\mathcal{j}= 1\}$ nonzero elements of $\boldsymbol{x}_{\mathcal{j}}$, equal to the number of occurrences of the single feature $f_{\mathcal{j}}$ in the sample. Because context lies on the unit circle, $\boldsymbol{x}_{\mathcal{j}}$ is the unit vector with nonzero entries corresponding to locations in the list or time in the sample when elements of $\mathcal{j}$ are observed: $$\boldsymbol{x}_\mathcal{j}(i) = \frac{1}{\sqrt{\#\{ i : f_i^\top
 f_\mathcal{j}= 1\} }} \times \left\{\begin{array}{c}1 \quad f_i^\top f_\mathcal{j}= 1, \\ 0 \quad otherwise. \end{array}\right.$$

Now consider the inner product $\boldsymbol{x}_\mathcal{j}\cdot
\boldsymbol{x}_{\mathcal{k}}$: the sum of products of entries of $\boldsymbol{x}_{\mathcal{j}}$ and $\boldsymbol{x}_{\mathcal{k}}$. These are entries of ones and zeros scaled by the square root of the number of non-zero entries. Thus $$\begin{eqnarray*}
\boldsymbol{x}_\mathcal{j}\cdot \boldsymbol{x}_{\mathcal{k}} & = & \#\{ i :
 (f_{i}^\top
 f_\mathcal{j}\neq 0) \, \&\,
(f_{i}^\top f_{\mathcal{k}} \neq 0)\} \times \frac{1}{\sqrt{\#\{i : f_{i}^\top
 f_\mathcal{j}= 1\} } }\frac{1}{\sqrt{\# \{i : f_{i}^\top
 f_\mathcal{k}= 1\} } } \\
& = & P(\mathcal{j}, \mathcal{k})n \times
 \frac{1}{\sqrt{P(\mathcal{j})n}}\frac{1}{\sqrt{P(\mathcal{k})n}}.
\end{eqnarray*}$$ Dividing both the numerator and the denominator by $n$ gives the relative frequency in the observed sample. Assuming the frequency in the observed sample equals the population density yields (16).

Finally, (17) follows from $$P(h)P(d) =( P(h,d) + P(h,-d))P(d),$$ and dropping the constant of proportionality $1/\sqrt{P(d)}$. Equation (19) follows from applying (16) to both sides of (18) and rearranging. ◻

*Proof of Theorem 2.* Because we are only concerned about the relative ranking of $\boldsymbol{x}_{h}\cdot \boldsymbol{x}_d$ and $\boldsymbol{x}_{-h}\cdot
 \boldsymbol{x}_d$, it suffices to consider (17), which we can rewrite as: $$\begin{eqnarray}
\boldsymbol{x}_h \cdot \boldsymbol{x}_d & \propto & \frac{P(h|d)P(d)}{\sqrt{P(h|d)P(d)
 + P(h|{-d})P({-d})}} \\ 
& \propto & \sqrt{\frac{P(h|d)}{P(d)
 + (P(h|{-d})/P(h|d))P(-d)}} \tag{A.1}
\end{eqnarray}$$ which is increasing in $P(h|d)$ and decreasing in $P(h|{-d})$.

Suppose the first condition in the theorem holds. $P'(h|d)>P(h|d)$ implies $$\begin{eqnarray*}
\sqrt{\frac{P'(h|d)}{P'(d)
 + (P'(h|{-d})/P'(h|d))P'({-d})}} & = & \sqrt{\frac{P'(h|d)}{P(d)
 + (P(h|{-d})/P'(h|d))P({-d})}} \\ & >& \sqrt{\frac{P(h|d)}{P(d)
 + (P(h|{-d})/(P(h|d))P({-d})}} ,
\end{eqnarray*}$$ where the equality follows from the assumption that $P(d)$ and $P(h|{-d})$ remain unchanged, and the inequality follows from the fact that (A.1) is increasing in $P(h|d)$. This shows $\boldsymbol{x}'_{h}\cdot \boldsymbol{x}'_d>\boldsymbol{x}_h\cdot
 \boldsymbol{x}_d$. Moreover, because we have assumed that $P'({-h}|d)\leq P({-h}|d)$ for hypothesis ${-h}\in H$, similar reasoning implies $$\begin{eqnarray*}
\sqrt{\frac{P'({-h}|d)}{P'(d)
 + (P'({-h}|{-d})/P'({-h}|d))P'({-d})}} & = & \sqrt{\frac{P'({-h}|d)}{P(d)
 + (P({-h}|{-d})/P'({-h}|d))P({-d})}} \\ & \leq& \sqrt{\frac{P({-h}|d)}{P(d)
 + (P({-h}|{-d})/(P({-h}|d))P({-d})}} ,
\end{eqnarray*}$$ so $\boldsymbol{x}_{-h}\cdot \boldsymbol{x}_d\geq \boldsymbol{x}'_{-h}\cdot \boldsymbol{x}'_d$. Putting these together, we have (21).

Now suppose instead that the second condition in the theorem holds. $P'(h|{-d})<P(h|{-d})$ implies $$\begin{eqnarray*}
\sqrt{\frac{P'(h|d)}{P'(d)
 + (P'(h|{-d})/P'(h|d))P'({-d})}} & = & \sqrt{\frac{P(h|d)}{P(d)
 + (P'(h|{-d})/P(h|d))P({-d})}} \\ & >& \sqrt{\frac{P(h|d)}{P(d)
 + (P(h|{-d})/(P(h|d))P({-d})}} ,
\end{eqnarray*}$$ where the first equality follows from the assumption that $P(d)$ and $P(h|d)$ remain unchanged, and the second follows from the fact that (A.1) is decreasing in $P(h|{-d})$. This shows $\boldsymbol{x}'_{h}\cdot \boldsymbol{x}'_d>\boldsymbol{x}_h\cdot
 \boldsymbol{x}_d$. Moreover, because we have assumed that $P'({-h}|{-d})\geq P({-h}|{-d})$ for hypothesis ${-h}\in H$, similar reasoning implies $$\begin{eqnarray*}
\sqrt{\frac{P'({-h}|d)}{P'(d)
 + (P'({-h}|{-d})/P'({-h}|d))P'({-d})}} & = & \sqrt{\frac{P({-h}|d)}{P(d)
 + (P'({-h}|{-d})/P({-h}|d))P({-d})}} \\ & \leq& \sqrt{\frac{P({-h}|d)}{P(d)
 + (P({-h}|{-d})/(P({-h}|d))P({-d})}} ,
\end{eqnarray*}$$ so $\boldsymbol{x}_{-h}\cdot \boldsymbol{x}_d\geq \boldsymbol{x}'_{-h}\cdot \boldsymbol{x}'_d$. Putting these together, we have (21). ◻

*Proof of Theorem 3.* Suppose that the statement were false. Then there is a sequence of samples, indexed by $n$, such that as $P^{(n)}(h|d)$ approaches 1, the inequality is violated. Consider a subsequence such that $P^{(n)}(h|d)$ monotonically approaches 1, and simultaneously $P^{(n)}(-h|d)$ monotonically approaches zero. The latter is possible because $P(-h|d)\leq 1- P(h|d)$, and is bounded below by zero. It follows from (16) that $$\begin{eqnarray*}
\lim_{n\rightarrow\infty} \frac{\boldsymbol{x}^{(n)}_{-h}\cdot \boldsymbol{x}^{(n)}_d}{\boldsymbol{x}^{(n)}_{h}\cdot 
 \boldsymbol{x}^{(n)}_d} & = & \lim_{n\rightarrow\infty} 
 \frac{P^{(n)}(-h,d)}{\sqrt{P^{(n)}(-h)}}\frac{\sqrt{P^{(n)}(h)}}{P^{(n)}(h,d)}\\
& = & \lim_{n\rightarrow\infty}
 \sqrt{\frac{P^{(n)}(h)}{P^{(n)}(-h)}}\frac{P^{(n)}(-h|d)}{P^{(n)}(h|d)}
 \\
 & = &
 \lim_{n\rightarrow\infty}\sqrt{\frac{P^{(n)}(h)}{P^{(n)}(-h)}}
 \lim_{n\rightarrow\infty}\frac{P^{(n)}(-h|d)}{P^{(n)}(h|d)}
 = 0
\end{eqnarray*}$$ The last line follows because the limits of both terms are well-defined because $P(-h|-d)$ is unchanged. Moreover, $\frac{P^{(n)}(-h|d)}{P^{(n)}(h|d)}$ decreases monotonically to zero, whereas $\sqrt{\frac{P^{(n)}(h)}{P^{(n)}(-h)}}$ is bounded. Therefore, there exists an $N$ such that $\frac{\boldsymbol{x}^{(n)}_{-h}\cdot \boldsymbol{x}^{(n)}_d}{\boldsymbol{x}^{(n)}_{h}\cdot 
 \boldsymbol{x}^{(n)}_d}<1$ for $n> N$, which is a contradiction. ◻

*Proof of Theorem 4.* Suppose that the statement were false. Then there is a sequence of samples, indexed by $n$, such that as $P^{(n)}(h)$ monotonically approaches 1 and $P^{(n)}(-h)$ monotonically approaches zero, the inequality is violated. It follows from (16) that $$\begin{eqnarray*}
\lim_{n\rightarrow\infty} \frac{\boldsymbol{x}^{(n)}_{h}\cdot \boldsymbol{x}^{(n)}_d}{\boldsymbol{x}^{(n)}_{-h}\cdot 
 \boldsymbol{x}^{(n)}_d} & = & \lim_{n\rightarrow\infty} 
 \frac{P^{(n)}(h,d)}{\sqrt{P^{(n)}(h)}}\frac{\sqrt{P^{(n)}(-h)}}{P^{(n)}(-h,d)}\\
& = & \lim_{n\rightarrow\infty}
 \sqrt{\frac{P^{(n)}(-h)}{P^{(n)}(h)}}\frac{P^{(n)}(h|d)}{P^{(n)}(-h|d)}
 \\
 & = &
 \lim_{n\rightarrow\infty}\sqrt{\frac{P^{(n)}(-h)}{P^{(n)}(h)}}
 \lim_{n\rightarrow\infty}\frac{P^{(n)}(h|d)}{P^{(n)}(-h|d)}
 = 0
\end{eqnarray*}$$ The last line follows because both terms are well-defined, and indeed $\frac{P^{(n)}(h|d)}{P^{(n)}(-h|d)}$ is constant. Moreover, $\sqrt{\frac{P^{(n)}(-h)}{P^{(n)}(h)}}$ monotonically decreases to zero. Therefore, there exists an $N$ such that $\frac{\boldsymbol{x}^{(n)}_{h}\cdot \boldsymbol{x}^{(n)}_d}{\boldsymbol{x}^{(n)}_{-h}\cdot 
 \boldsymbol{x}^{(n)}_d}<1$ for $n> N$, which is a contradiction. ◻

*Proof of Theorem 5.* Equation 30 follows from the Model Summary, with the composite representation $f_{h_1} + f_{h_2}$ forming the target. Equation 32 follows from Theorem 1. Given (31), (33) follows from substituting (31) and (32) into (30), dividing both sides by $\sqrt{P(d)}$ to create conditional probabilities and then rearranging, noting that, by the laws of probabilities, $P(h_1\cap h_2)/P(h_1) = P(h_2\cond h_1)$.

Therefore, it suffices to prove (31). Consider that $$\boldsymbol{x}_{h_1\cap h_2} \propto M(f_{h_1} + f_{h_2})$$ The unscaled context vector $M(f_{h_1} + f_{h_2})$ will have entries equal to 1 corresponding to times when either $h_1$ or $h_2$ are observed (but not both) and a 2 corresponding to times when both $h_1$ and $h_2$ are observed. Therefore, $(M(f_{h_1} +
f_{h_2}))^\top M(f_{h_1} +
f_{h_2}) = \#\{h_1 without h_2 \} + \#\{h_2 without h_1\} + 4\#\{h_1\cap
h_2\} = \#\{h_1\} + \#\{h_2\} + 2\#\{h_1\cap h_2\}$. When divided by the total number of experiences, this becomes $P(h_1)+P(h_2)+2P(h_1\cap h_2)$. In the numerator, we see cases where $d$ and $h_1$ coincide, and $d$ and $h_2$ coincide. There are $\#\{h_1\cap d\} + \#\{h_2 \cap d\}$ cases. Dividing by the number of experiences yields (31). ◻

# A retrieved-context interpretation of composite representations 

Subjects clearly bind a pair together in memory, suggesting a strong form of temporal contiguity intra-pair. To capture the strength of intra-pair associations, we assume that items viewed (nearly) simultaneously are viewed under the same context. To operationalize this, we assume that context only evolves if something distracts the agent. If there is no distraction, then context remains the same. If there is a distraction, by definition, that introduces orthogonal features, and context jumps to a point that is orthogonal to current context: $$
 x_{i + 1} \left\{\begin{array}{lll} = & x_i & if no distractor, \\
 \in & \{x_1,\ldots,x_i\}^\perp & otherwise. \end{array} \right.,
\tag{B.1}
$$ where $\{x_1,\ldots,x_i\}^\perp$ denotes the set of vectors orthogonal to previous contexts. This accounts for strong intra-pair associations because pairs of features, such as 'Blue' and 'Number,' occur under the same context and are retrieved together.

In the main text, an object's features form a single composite feature vector, encoded under a single context. Retrieved-context theory provides the underlying account. The features of an object are not taken in all at once; they are processed over a period of time, as (Polyn and Woodman 2026) assume for the items of a visual display. As each feature arrives, it binds to the current context through the outer product (5). If nothing distracts the agent while the object is in view---the no-distraction case of (B.1)---context does not move between features, and each feature binds to the same context $x$. Encoding 'Blue' and then 'Number' under an unchanged context, $$x f_{\textsc{ Blue}}^\top + x f_{\textsc{ Number}}^\top
= x \left(f_{\textsc{ Blue}}+ f_{\textsc{ Number}}\right)^\top,$$ is identical to encoding the composite vector at once. The composite representation of the main text is therefore not an additional assumption but the outcome of contextual binding: sequential processing of features, under an unchanging context, delivers the object as a single vector. (Jin et al. 2024) define items as feature vectors in the same manner, and generalize the binding process to autoregressive context, in which contextual drift within and between objects is gradual rather than all-or-nothing.

# Manipulation of recall through cues 

Not surprisingly, this model which is designed to account for the role of cues, also accounts for cue-dependent recall as demonstrated by the third study of (Bordalo et al. 2021). Study 3 manipulates Study 1 by introducing a third attribute to the items: font size.[^27] All subjects are shown 10 large orange numbers, 15 small blue numbers, and 25 large blue words. There are then two treatments. Subjects in the color treatment are asked 22 (what is the likely color of a number) and 22 (what is the probability that a number is orange). Subjects in the size treatment are instead asked about size:

5. "An image was randomly drawn from the images that were just shown to you. The chosen image showed a number. What is the likely font size of a randomly drawn number?" 

6. "An image was randomly drawn from the images that were just shown to you. The chosen image showed a number. What is the probability that a randomly drawn number is large?" 

Regardless of the treatment, the Bayesian response should be the same. The goal of the study is therefore to study the importance of the cue, specifically to test whether the associations formed with the large blue words affect the judgments, despite their irrelevance to the questions.

(Bordalo et al. 2021) predict that in the color treatment, agents are more likely to recall that the item is orange than they are that the item is large in the size treatment, which is in fact what the data show.

Our model makes the same prediction. Intuitively, in the color treatment, the presence of large *blue* words weakens the association between number and blue; whereas in the size treatment, the presence of *large* blue words weakens the association between number and orange (since both are large).

Formally, in the color treatment, the agent evaluates the inner products: $$\boldsymbol{x}_{\textsc{ Blue}}\cdot \boldsymbol{x}_{\textsc{ Number}}= \frac{P(\textsc{ Blue},\textsc{ Number})}{\sqrt{P(\textsc{ Blue})P(\textsc{ Number})}} = \frac{15}{\sqrt{15+25}\sqrt{25}},$$ and $$\boldsymbol{x}_{\textsc{ Orange}}\cdot \boldsymbol{x}_{\textsc{ Number}}= \frac{P(\textsc{ Orange},\textsc{ Number})}{\sqrt{P(\textsc{ Orange})P(\textsc{ Number})}} = \frac{10}{\sqrt{10}\sqrt{25}}.$$ In the size treatment, the agent instead evaluates $$\boldsymbol{x}_{\textsc{ Small}}\cdot \boldsymbol{x}_{\textsc{ Number}}= \frac{P(\textsc{ Small},\textsc{ Number})}{\sqrt{P(\textsc{ Small})P(\textsc{ Number})}} = \frac{15}{\sqrt{15}\sqrt{25}}$$ and $$\boldsymbol{x}_{\textsc{ Large}}\cdot \boldsymbol{x}_{\textsc{ Number}}= \frac{P(\textsc{ Large},\textsc{ Number})}{\sqrt{P(\textsc{ Large})P(\textsc{ Number})}} = \frac{10}{\sqrt{10 + 25}\sqrt{25}}.$$ In the color treatment, the ratio of inner products is $$\frac{\boldsymbol{x}_{\textsc{ Orange}}\cdot \boldsymbol{x}_{\textsc{ Number}}}{\boldsymbol{x}_{\textsc{ Blue}}\cdot \boldsymbol{x}_{\textsc{ Number}}} \approx 1.3,$$ whereas in the size treatment, the corresponding ratio is $$\frac{\boldsymbol{x}_{\textsc{ Large}}\cdot \boldsymbol{x}_{\textsc{ Number}}}{\boldsymbol{x}_{\textsc{ Small}}\cdot \boldsymbol{x}_{\textsc{ Number}}} \approx 0.4.$$ Thus, the model predicts that subjects are more likely to judge the number to be orange in the color treatment versus large in the size treatment. Likewise, under a Luce choice rule, the subjective probability of orange/large will be higher in the color treatment.

Anderson, J. R. 1974. "Retrieval of Propositional Information from Long-Term Memory." *Cognitive Psychology* 6(4): 451--74.

Barberis, Nicholas, Andrei Shleifer, and Robert Vishny. 1998. "A Model of Investor Sentiment." *Journal of Financial Economics* 49 (3): 307--43.

Benjamin, Daniel J. 2019. "Errors in Probabilistic Reasoning and Judgment Biases." In *Handbook of Behavioral Economics: Foundations and Applications 2*, edited by B. Douglas Bernheim, Stefano DellaVigna, and David Laibson, vol. 2. North-Holland.

Bhatia, Sudeep. 2017. "Associative Judgement and Vector Space Semantics." *Psychological Review* 124 (1): 1--20.

Bogacz, Rafal, Eric Brown, Jeff Moehlis, Philip Holmes, and Jonathan D. Cohen. 2006. "The Physics of Optimal Decision Making: A Formal Analysis of Models of Performance in Two-Alternative Forced-Choice Tasks." *Psychological Review* 113 (4): 700--765. <https://doi.org/.4.700>.

Bordalo, Pedro, Katherine Coffman, Nicola Gennaioli, Frederik Schwerter, and Andrei Shleifer. 2021. "Memory and Representativeness." Doi:10.1037/rev0000251. *Psychological Review* (US; Shleifer, Andrei: Department of Economics, Harvard University, 1805 Cambridge Street, Cambridge, MA, US, 02138, shleifer`\char64`{=latex}fas.harvard.edu) 128 (1): 71--85. <https://doi.org/10.1037/rev0000251>.

Bordalo, Pedro, Katherine Coffman, Nicola Gennaioli, and Andrei Shleifer. 2016. "Stereotypes." *The Quarterly Journal of Economics* 131 (4): 1753--94. <https://doi.org/10.1093/qje/qjw029>.

Bordalo, Pedro, John J. Conlon, Nicola Gennaioli, Spencer Y. Kwon, and Andrei Shleifer. 2023. "Memory and Probability." *The Quarterly Journal of Economics* 138 (1): 265--311. <https://doi.org/10.1093/qje/qjac031>.

Bordalo, Pedro, John J. Conlon, Nicola Gennaioli, Spencer Y. Kwon, and Andrei Shleifer. 2026. "How People Use Statistics." *Review of Economic Studies* 93 (1): 250--85. <https://doi.org/10.1093/restud/rdaf022>.

Bordalo, Pedro, Nicola Gennaioli, Rafael La Porta, and Andrei Shleifer. 2019. "Diagnostic Expectations and Stock Returns." *The Journal of Finance* 74 (6): 2839--74. https://doi.org/<https://doi.org/10.1111/jofi.12833>.

Bordalo, Pedro, Nicola Gennaioli, and Andrei Shleifer. 2018. "Diagnostic Expectations and Credit Cycles." *The Journal of Finance* 73 (1): 199--227. <https://doi.org/doi:10.1111/jofi.12586>.

Bordalo, Pedro, Nicola Gennaioli, and Andrei Shleifer. 2020. "Memory, Attention, and Choice." *The Quarterly Journal of Economics* 135 (3): 1399--442. <https://doi.org/10.1093/qje/qjaa007>.

Bordalo, Pedro, Nicola Gennaioli, Andrei Shleifer, and Stephen J. Terry. 2026. "Real Credit Cycles." *American Economic Review* 116 (4): 1274--308. <https://doi.org/10.1257/aer.20211820>.

Brown, J., V. J. Lewis, and A. F. Monk. 1977. "Memorability, Word Frequency and Negative Recognition." *Quarterly Journal of Experimental Psychology* 29: 461--73.

Campbell, John Y., and Robert J. Shiller. 1988. "The Dividend-Price Ratio and Expectations of Future Dividends and Discount Factors." *Review of Financial Studies* 1 (3): 195--228.

Casscells, Ward, Arno Schoenberger, and Thomas B. Graboys. 1978. "Interpretation by Physicians of Clinical Laboratory Results." Doi: 10.1056/NEJM197811022991808. *New England Journal of Medicine* 299 (18): 999--1001. <https://doi.org/10.1056/NEJM197811022991808>.

Conlon, John J., and Spencer Y. Kwon. 2025. "Beliefs from Cues." Unpublished manuscript.

Dennis, S., and M. S. Humphreys. 2001. "A Context Noise Model of Episodic Word Recognition." *Psychological Review* 108: 452--78.

Dougherty, Michael R. P., Charles F. Gettys, and Eve E. Ogden. 1999. "MINERVA-DM: A Memory Processes Model for Judgments of Likelihood." *Psychological Review* 106 (1): 180--209. <https://doi.org/10.1037/0033-295X.106.1.180>.

Eddy, David M. 1982. "Probabilistic Reasoning in Clinical Medicine: Problems and Opportunities." In *Judgment Under Uncertainty: Heuristics and Biases*, edited by Daniel Kahneman, Paul Slovic, and Amos Tversky. Cambridge University Press.

Estes, W. K. 1976. "[The cognitive side of probability learning]." *Psychological Review* 83 (1): 37--64. <https://doi.org/10.1037/0033-295X.83.1.37>.

Estes, William K. 1972. "Research and Theory on the Learning of Probabilities." *Journal of the American Statistical Association* 67 (337): 81--102. <https://www.jstor.org/stable/2284706>.

Fama, Eugene F., and Kenneth R. French. 1992. "The Cross-Section of Expected Stock Returns." *Journal of Finance* 47: 427--65.

Gennaioli, Nicola, and Andrei Shleifer. 2010. "What Comes to Mind." *The Quarterly Journal of Economics* 125 (4): 1399--433. <http://www.jstor.org.proxy.library.upenn.edu/stable/40961010>.

Gennaioli, Nicola, and Andrei Shleifer. 2018. *A Crisis of Beliefs: Investor Psychology and Financial Fragility*. Princeton University Press.

Gigerenzer, Gerd. 1996. "On Narrow Norms and Vague Heuristics: A Reply to Kahneman and Tversky (1996)." *Psychological Review* 103 (3): 592--96. <https://doi.org/10.1037/0033-295X.103.3.592>.

Glanzer, M., and J. K. Adams. 1985. "The Mirror Effect in Recognition Memory." *Memory & Cognition* 13 (1): 8--20.

Glanzer, M., J. K. Adams, G. Iverson, and K. Kim. 1993. "The Regularities of Recognition Memory." *Psychological Review* 100 (3): 546--67.

Gomes, João F, Marco Grotteria, and Jessica A Wachter. 2019. "Cyclical Dispersion in Expected Defaults." *Review of Financial Studies* 32 (4): 1275--308. <https://doi.org/10.1093/rfs/hhy085>.

Gormsen, Niels Joachim, and Eben Lazarus. 2026. "Interest Rates and Equity Valuations." Unpublished manuscript.

Gourio, François. 2012. "Disaster Risk and Business Cycles." *American Economic Review* 102 (6): 2734--66. <https://doi.org/10.1257/aer.102.6.2734>.

Guo, Hongye, and Jessica A. Wachter. 2025. ""Superstitious" Investors." *Review of Asset Pricing Studies* 15 (1): 1--45.

Hall, Robert E. 2017. "High Discounts and High Unemployment." *The American Economic Review* 107 (2): 305--30. <http://www.jstor.org.proxy.library.upenn.edu/stable/24911334>.

Han, S., and I. G. Dobbins. 2008. "Examining Recognition Criterion Rigidity During Testing Using a Biased-Feedback Technique: Evidence for Adaptive Criterion Learning." *Memory & Cognition* 36 (4): 703--15.

Harbison, J. Isaiah, Michael R. Dougherty, Eddy J. Davelaar, and Basma Fayyad. 2009. "On the Lawfulness of the Decision to Terminate Memory Search." *Cognition* 111 (3): 397--402. <https://doi.org/10.1016/j.cognition.2009.03.002>.

Hirshman, E. 1995. "Decision Processes in Recognition Memory: Criterion Shifts and the List-Strength Paradigm." *Journal of Experimental Psychology: Learning, Memory, & Cognition* 21: 302--13.

Hockley, W. E. 1992. "Item Versus Associative Information: Further Comparisons of Forgetting Rates." *Journal of Experimental Psychology: Learning, Memory, and Cognition* 18: 1321--30.

Hockley, W. E., and B. B. Murdock. 1987. "A Decision Model for Accuracy and Response Latency in Recognition Memory." *Psychological Review* 94: 341--58.

Howard, M. W., and M. J. Kahana. 2002. "A Distributed Representation of Temporal Context." *Journal of Mathematical Psychology* 46 (3): 269--99. <https://doi.org/10.1006/jmps.2001.1388>.

Jin, Beige J., David J. Halpern, Jessica A. Wachter, and Michael J. Kahana. 2024. "A Theory of Memory for Items and Associations." Unpublished manuscript.

Kahana, M. J. 1996. "Associative Retrieval Processes in Free Recall." *Memory & Cognition* 24 (1): 103--9. <https://doi.org/10.3758/BF03197276>.

Kahana, M. J. 2012. *Foundations of Human Memory*. Oxford University Press.

Kahana, M. J., L. J. Lohnas, M. K. Healey, et al. 2024. "The Penn Electrophysiology of Encoding and Retrieval Study." *Journal of Experimental Psychology: Learning, Memory, and Cognition* 50 (9): 1421--43.

Kahneman, Daniel, and Amos Tversky. 1972. "Subjective Probability: A Judgment of Representativeness." *Cognitive Psychology* 3 (3): 430--54. https://doi.org/<https://doi.org/10.1016/0010-0285(72)90016-3>.

Kahneman, Daniel, and Amos Tversky. 1973. "On the Psychology of Prediction." *Psychological Review* 80 (4): 237--51. https://doi.org/<https://doi.org/10.1037/h0034747>.

Kilic, Mete, and Jessica A Wachter. 2018. "Risk, Unemployment, and the Stock Market: A Rare-Event-Based Explanation of Labor Market Volatility." *The Review of Financial Studies* 31 (12): 4762--814. <https://doi.org/10.1093/rfs/hhy008>.

Krishnamurthy, Arvind, and Annette Vissing-Jorgensen. 2012. "The Aggregate Demand for Treasury Debt." *Journal of Political Economy* 120 (2): 233--67.

La Porta, Rafael. 1996. "Expectations and the Cross-Section of Stock Returns." *The Journal of Finance* 51 (5): 1715--42. <https://doi.org/doi:10.1111/j.1540-6261.1996.tb05223.x>.

Lamont, Owen A., and Richard H. Thaler. 2003. "Can the Market Add and Subtract? Mispricing in Tech Stock Carve-Outs." *Journal of Political Economy* 111 (2): 227--68.

Lettau, Martin, and Jessica A. Wachter. 2007. "Why Is Long-Horizon Equity Less Risky? A Duration-Based Explanation of the Value Premium." *Journal of Finance* 62: 55--92.

Lohnas, Lynn J., Sean M. Polyn, and Michael J. Kahana. 2015. "Expanding the Scope of Memory Search: Modeling Intralist and Interlist Effects in Free Recall." *Psychological Review* 122 (2): 337--63.

Luce, R. Duncan. 1959. *Individual Choice Behavior*. Wiley.

Ma, Debbie S., Joshua Correll, and Bernd Wittenbrink. 2015. "The Chicago Face Database: A Free Stimulus Set of Faces and Norming Data." *Behavior Research Methods* 47 (4): 1122--35.

McGovern, J. B. 1964. "Extinction of Associations in Four Transfer Paradigms." *Psychological Monographs: General and Applied* 78 (16): 1--21.

Metcalfe, J. 1991. "Recognition Failure and the Composite Memory Trace in CHARM." *Psychological Review* 98: 529--53. <https://doi.org/10.1037/0033-295X.98.4.529>.

Miller, Jonathan F., Christoph T. Weidemann, and Michael J. Kahana. 2012. "Recall Termination in Free Recall." *Memory & Cognition* 40: 540--50.

Miller, Max, James Paron, and Jessica A. Wachter. 2026. "Sovereign Default and the Decline in Interest Rates." <https://doi.org/10.1093/rfs/hhag025>.

Mullainathan, Sendhil. 2002. "A Memory-Based Model of Bounded Rationality." *The Quarterly Journal of Economics* 117 (3): 735--74. <http://www.jstor.org/stable/4132488>.

Murdock, B. B. 1965. "Signal-Detection Theory and Short-Term Memory." *Journal of Experimental Psychology* 70 (5): 443--47. <https://doi.org/10.1037/h0022543>.

Murdock, B. B. 1974. *Human Memory: Theory and Data*. Lawrence Erlbaum; Associates.

Murdock, B. B., and W. E. Hockley. 1989. "Short-Term Memory for Associations." In *The Psychology of Learning and Motivation: Advances in Research and Theory*, edited by G. H. Bower, vol. 24. Academic Press.

Nagel, Stefan, and Zhengyang Xu. 2022. "Asset Pricing with Fading Memory." *Review of Financial Studies* 35 (5): 2190--245.

Nobel, P. A., and R. M. Shiffrin. 2001. "Retrieval Processes in Recognition and Cued Recall." *Journal of Experimental Psychology: Learning Memory, and Cognition* 27: 384--413.

Osth, Adam F, and Simon Dennis. 2024. "Global Matching Models of Recognition Memory." In *Oxford Handbook of Human Memory*, edited by Michael J. Kahana and Anthony D. Wagner, vol. 1. Oxford University Press.

Osth, Adam F., and Julian Fox. 2019. "Are Associations Formed Across Pairs? A Test of Learning by Temporal Contiguity in Associative Recognition." *Psychonomic Bulletin & Review* 26 (6): 1650--56. <https://doi.org/10.3758/s13423-019-01616-7>.

[Pantelis, P. C., M. K. van Vugt, R. Sekuler, H. R. Wilson, and M. J. Kahana]. 2008. "Why Are Some People's Names Easier to Learn Than Others? The Effects of Face Similarity on Memory for Face-Name Associations." *Memory & Cognition* 36 (6): 1182--95.

Pazdera, J. K., and M. J. Kahana. 2023. "Modality Effects in Free Recall: A Retrieved-Context Account." *Journal of Experimental Psychology: Learning, Memory, and Cognition* 49 (6): 866--88. <https://doi.org/10.1037/xlm0001140>.

Polk, Christopher, and Tuomo Vuolteenaho. 2026. "Purifying the Equity Premium." Unpublished manuscript.

Polyn, Sean M., and Geoffrey F. Woodman. 2026. "Capacity Not Required: A Long-Term Memory Model That Exhibits Key Signatures of Working Memory." *Psychological Review* 133 (3): 700--718. <https://doi.org/10.1037/rev0000588>.

Raaijmakers, J. G. W., and R. M. Shiffrin. 1980. "SAM: A Theory of Probabilistic Search of Associative Memory." In *The Psychology of Learning and Motivation: Advances in Research and Theory*, edited by G. H. Bower, vol. 14. Academic Press. <https://doi.org/10.1016/S0079-7421(08)60162-0>.

Raaijmakers, J. G. W., and R. M. Shiffrin. 1981. "Search of Associative Memory." *Psychological Review* 88 (2): 93--134. <https://doi.org/10.1037/0033-295X.88.2.93>.

Roberts, W. A. 1972. "Free Recall of Word Lists Varying in Length and Rate of Presentation: A Test of Total-Time Hypotheses." *Journal of Experimental Psychology* 92 (3): 365--72. <https://doi.org/10.1037/h0032278>.

Samuelson, Paul A. 1966. "Science and Stocks." *Newsweek*, 92.

Shiffrin, R. M. 1970. "Memory Search." In *Models of Human Memory*, edited by D. A. Norman. Academic Press.

Stanislaw, Harold, and Natasha Todorov. 1999. "Calculation of Signal Detection Theory Measures." *Behavior Research Methods, Instruments, & Computers* 31 (1): 137--49. <https://doi.org/10.3758/bf03207704>.

Tversky, A, and D Kahneman. 1973. "[Availability: A heuristic for judging frequency and probability]." *Cognitive Psychology* 5 (2): 207--32.

Tversky, Amos, and Daniel Kahneman. 1974. "Judgment Under Uncertainty: Heuristics and Biases." *Science* 185 (4157): 1124--31. <http://www.jstor.org.proxy.library.upenn.edu/stable/1738360>.

Tversky, Amos, and Daniel Kahneman. 1983. "Extensional Versus Intuitive Reasoning: The Conjunction Fallacy in Probability Judgment." *Psychological Review* 90 (4): 293--315. <https://doi.org/10.1037/0033-295X.90.4.293>.

[ van Binsbergen, Jules H.] 2026. "Duration-Based Stock Valuation: Reassessing Stock Market Performance and Volatility." *Journal of Financial Economics*.

Wachter, Jessica A, and Michael Jacob Kahana. 2024. "A Retrieved-Context Theory of Financial Decisions." *The Quarterly Journal of Economics* 139 (2): 1095--147. <https://doi.org/10.1093/qje/qjad050>.

Wald, Abraham. 1947. *Sequential Analysis*. Wiley.

Yearsley, James M., and Jennifer S. Trueblood. 2018. "A Quantum Theory Account of Order Effects and Conjunction Fallacies in Political Judgments." *Psychonomic Bulletin & Review* 25 (4): 1517--25.

Zaromb, F. M., M. W. Howard, E. D. Dolan, et al. 2006. "Temporal Associations and Prior-List Intrusions in Free Recall." *Journal of Experimental Psychology: Learning, Memory, and Cognition* 32 (4): 792--804. <https://doi.org/10.1037/0278-7393.32.4.792>.

[^1]: Nia Therapeutics, Inc. mjkahana@niatx.com.

[^2]: Department of Finance, The Wharton School, University of Pennsylvania. sovemba@wharton.upenn.edu.

[^3]: Stanford University, Graduate School of Business. jparon@stanford.edu.

[^4]: Corresponding author. Department of Finance, The Wharton School, University of Pennsylvania, 3620 Locust Walk, Philadelphia, PA 19104, and NBER. jwachter@wharton.upenn.edu.

[^5]: We thank Sudeep Bhatia, Pedro Bordalo, Constantin Charles, Alice Healy, Spencer Kwon, Peter Maxted, Nikolai Roussanov, John Sakon, Jennifer Trueblood (discussant), Yao Zeng, and participants at the Society for Financial Studies Cavalcade, the 2024 Memory, Beliefs, and Choice Meeting, the 2026 Context and Episodic Memory Symposium, the 2026 Fama--Miller Conference in Behavioral Finance and Decision Making at Chicago Booth, Carnegie Mellon University, London Business School, and the University of Pennsylvania for helpful comments. We have no conflicts to disclose. We are grateful for financial support from NIH grant MH55687.

[^6]: *We use the notation $-h, h$ to denote generic distinct elements of $H$. In contrast, we use $-d$ to denote $D\setminus\{d\}$. This removes the need for unnecessary subscripts. In all of the examples we consider, $D$ consists of two elements, which implies that the notation is consistent across $D$ and $H$. However, nothing in the analysis requires that $D$ consist of only two elements.*

[^7]: See Wachter and Kahana (2024, fig. 2).

[^8]: In practice a subject may come into an experiment with a very different database from the one that the experimenter provides. More generally, the memory, beliefs, and choices of individuals may be driven by $M_0$. Allowing $M_0$ to be unrestricted, however, just moves the explanatory problem into $M_0$ itself. In the examples that follow, we either keep $M_0$ at zero or change it by a single parameter that is common to all subjects (we also introduce randomly distributed noise to capture subject-specific experiences, which the model does not include). The disciplining of $M_0$ is an interesting topic for future research.

[^9]: The theorems below highlight the importance of $P(h,{-d})$ in likelihood judgments regarding $P(h,d)$. The importance of $P(h,-d)$ is also recognized by (Bordalo et al. 2021) who explicitly incorporate it into a reduced-form model of probabilities. Section 5 compares our model with theirs.

[^10]: The link between judgments of likelihood, probability assessments, and numerical assessments is most likely enhanced when subjects are asked these questions as part of the same experiment, as in Bordalo et al. (2021). In this case, the initial answer given by the subject becomes a data point (Wachter and Kahana 2024; Mullainathan 2002) in their memory database.

[^11]: This exhibits kernel of truth because $P(h|d) = P(h,d)/P(d) \approx 0.001/0.05 =1/50$, whereas $P(h) = 1/1000$. Note that we have used $P(h,d) = P(h)$ under the assumption that the false negative rate $P(-d|h) = P(h,-d)/P(h) = 0$; further note $P(d) = P(h,d) + P({-h},d) = 0.001 + 0.05\times 0.999\approx
 0.05$. However, subjects are not reversing conditional probabilities. The modal response of 0.95 is neither $P(h|d)$ nor $P(d|h)$, but rather $P({-d}|{-h})$, or one minus the false positive rate $P(d|{-h})$.

[^12]: In the gray treatment, gray could also be considered as a third target. However, because no gray numbers were ever observed, its similarity to the cue is trivially zero, so we ignore it.

[^13]: For gray, the inner product will be zero, so no subject would ever say gray is most likely.

[^14]: (Yearsley and Trueblood 2018) show that subjects frequently commit the conjunction fallacy but not the double conjunction fallacy, in which the conjunction is judged more likely than both of its constituents. Our model produces this pattern as long as the two hypotheses are sufficiently asymmetric. The conjunction never ranks below both hypotheses, and, with $h_1$ the hypothesis that better matches the cue, it does not rank above $h_1$ as long as $P(h_2|d)/P(h_1|d) \leq \sqrt{1+P(h_2)/P(h_1)+2P(h_2|h_1)}-1$, the reverse of (33).

[^15]: (Gennaioli and Shleifer 2010) offer a different but related account of the conjunction fallacy. They consider an agent seeking to distinguish bank tellers from social workers, for example; such an agent would specifically recall bank tellers who are not feminists because they are less likely to be social workers. In our model, such bank tellers, like all bank tellers who are not Linda, pull the target context away from the cue.

[^16]: Under the multiplicative error of Section 4.2.3, the regressor would instead be log contextual similarity, and the restriction in Equation 37 would be $\delta_1/\delta_2 = \log 3/ (\log 3 - \log 2) \approx 2.71$. The data do not reject this value for either outcome, and the conclusions below are unchanged.

[^17]: A lure pair combines a face with a name that subjects never studied with it, so $P(h,d)=0$. By Theorem 1, its contextual similarity $P(h,d)/\sqrt{P(h)P(d)}$ is therefore zero.

[^18]: The ROC curve plots the hit rate against the false-alarm rate as the criterion moves from six to one. The AUC equals the probability that a randomly chosen target pair receives a higher rating than a randomly chosen lure pair, counting ties as one half. The AUC is 0.5 under random responding and 1 under perfect discrimination.

[^19]: We use $\Pti$ rather than the $\Phat$ of Section 2 because we do not take a stance on $\Phat$ being a subjective probability.

[^20]: For the LTG measure, analysts are instructed to forecast the company's annual increase in operating earnings "over its next full business cycle, typically spanning three to five years."

[^21]: This memory database could arise from the analyst organizing historical data at the time of analysis, or through the mechanism of thoughts becoming data (Wachter and Kahana 2024). 

[^22]: See, for example, (Guo and Wachter 2025), (Bordalo, Gennaioli, et al. 2026), (Gomes et al. 2019), and (Kilic and Wachter 2018).

[^23]: Interest rates serve as a countervailing force. If agents' beliefs are in regard to corporate earnings only, as opposed to broader economic growth, then interest rates would remain roughly constant or would partially but not fully adjust to the point that the decline in interest rates would offset future cash flow expectations. Alternatively, a standard assumption in these models is to assume that beliefs affect interest rates equally, but that the elasticity of intertemporal substitution exceeds 1, so the interest rate is relatively stable.

[^24]: As Samuelson memorably puts it: "To prove that Wall Street is an early omen of movements still to come in GNP, commentators quote economic studies alleging that market downturns predicted four out of the last five recessions. That is an understatement. Wall Street indexes predicted nine out of the last five recessions!" (Samuelson 1966).

[^25]: (Miller et al. 2026) calculate that, for the decline in growth and an increase in the discount factor to account for the decline in interest rates, the discount factor would have to rise to 0.997, and the cyclically adjusted price-earnings ratio would have exceeded 150, several times its observed value (their Figure 8). (Gormsen and Lazarus 2026) argue instead that the decline in rates largely reflects lower expected growth, which lowers expected cash flows as well. Their attribution requires that the real rate fall by about twice the decline in expected growth; they estimate this coefficient to be 1.8 in levels and 0.5 in three-year changes, a gap that they attribute to attenuation.

[^26]: (Miller et al. 2026) analyze the case of increased disaster risk; the case of increased risk aversion is similar.

[^27]: In Study 1, subjects are shown 10 orange numbers, 15 blue numbers, and 25 blue words. After observing the sequence, subjects are asked a series of questions:

 1. "An image was randomly drawn from the images that were just shown to you. The chosen image showed a number. What is the likely color of the chosen image?" 

 2. "An image was randomly drawn from the images that were just shown to you. The chosen image showed a number. What is the probability that the number is orange?" 

 3. "How many orange numbers were shown to you?" 

 4. "How many blue numbers were shown to you?"
