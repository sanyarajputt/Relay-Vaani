# Retrieval Evaluation Report

- Generated: 2026-11-11T16:31:14+05:30
- Questions: 15
- Retrieval methods: Semantic, BM25, Hybrid
- Results per method: 5
- Hybrid candidate pool: 20
- Ground truth: expected paper ID and exact version from questions.json

> Important: These are paper-level retrieval metrics. A passage from the expected paper is not automatically considered relevant evidence.

## 1. Overall comparison

| Method | Hit@1 | Hit@5 | MRR |
|---|---:|---:|---:|
| Semantic | 93.33% | 100.00% | 0.967 |
| BM25 | 80.00% | 100.00% | 0.900 |
| Hybrid | 100.00% | 100.00% | 1.000 |

Hit@1: expected paper/version appears first. Hit@5: expected paper/version appears within the first five results. MRR: mean reciprocal rank of the first expected-paper result.

## 2. Individual question results

### ATTN_01

**Question:** Why does the Transformer architecture eliminate recurrence?

**Expected source:** 1706.03762 (version 7)

**Support criteria:** Explains the motivation for replacing recurrent sequence processing, including parallelization and sequence modeling.

#### Semantic

1. **1706.03762 v7, page 2, chunk 1706.03762_v7_p2_c3**
   - Score: `0.4812365770339966`
   - Paper match: Expected paper/version
   - Passage: dependencies between input and output. the transformer allows for significantly more parallelization and can reach a new state of the art in translation quality after being trained for as little as twelve hours on eight p100 gpus. 2 background the goal of reducing sequential computation also forms the foundation of the extended neural gpu [ 16 ], bytenet [ 18 ] and convs2s [ 9 ], all of which use convolutional neural networks as basic building block, computing hidden representations in parallel for all input and output positions. in these models, the number of operations required to relate signals from two arbitrary input or output positions ...

2. **2410.00037 v1, page 13, chunk 2410.00037_v1_p13_c4**
   - Score: `0.46324649453163147`
   - Paper match: Other paper/version
   - Passage: ##temp, trdepth and lin so that softmax ( ls, k ) is a good approximation of the distribution of vs, k conditioned on all sub - sequences for the previous steps, and of the previous sub - sequences for the current step, e. g. ( softmax ( ls, 1 ) ≈p [ vs, 1 | v0,..., vs−1 ] softmax ( ls, k ) ≈p [ vs, k | v0,..., vs−1, vs, 1,... vs, k−1 ] if k > 1. ( 3 ) importantly, the number of steps in the temporal transformer is always equal to s, rather than k · s, and the number of steps in the depth transformer is at most k. in practice, 13

3. **2410.00037 v1, page 13, chunk 2410.00037_v1_p13_c2**
   - Score: `0.4495261013507843`
   - Paper match: Other paper/version
   - Passage: time dimension, forming a rq - transformer. later, yu et al. ( 2024 ) suggested a similar approach for byte - level modeling. rq - transformer. formally, the rq - transformer consists in two transformer models, as illustrated in figure 3. it consists of a temporal transformer, e. g. with the same archi - tecture as the one described for helium in section 3. 2, and a smaller depth transformer. we denote trtemp the function represented by the temporal transformer, and trdepth the one for the depth transformer. for simplicity, and for all steps s ≤s, we denote vs = ( vs, 1,..., vs, k ) the joint value of all sub - sequences at step s. for a give...

4. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `0.4347231388092041`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

5. **2507.07955 v2, page 5, chunk 2507.07955_v2_p5_c6**
   - Score: `0.42350828647613525`
   - Paper match: Other paper/version
   - Passage: - rich tokens, and this choice enables more controlled comparison with traditional bpe - based transformer baselines in our experiments. however, the modular design also allows straightforward substitution with alternative architectures ( e. g., a state space model, hybrid, or h - net itself ) as explored in our ablations. architectural guidelines. compared to standard isotropic models, the h - net ’ s structure introduces several new dimensions of architectural parameters to balance the parameter / compute allocation to each network. to simplify the search space, we follow a few general guidelines. 7we also sometimes refer to it as a probabi...

#### BM25

1. **2507.07955 v2, page 37, chunk 2507.07955_v2_p37_c4**
   - Score: `10.242606407119018`
   - Paper match: Other paper/version
   - Passage: we adjusted the number of layers in the main network of each model to account for slightly different compression ratios. specifically, the chinese - language models used a slightly higher total training flops target than the original language models, while the code models used a lower flops target. full architecture details and results are also in table 4. e. 3 dna architecture ablations h - net ( 1 - stage ) with an m3t1 encoder achieves 3. 6× the data efficiency of an isotropic architecture ( figure 6 ). as mentioned in the caption of table 5, we found that an m3t1 encoder outperformed a pure mamba - 2 m4 encoder ( table 7 ). putting a tran...

2. **1706.03762 v7, page 1, chunk 1706.03762_v7_p1_c2**
   - Score: `9.922621014421292`
   - Paper match: Expected paper/version
   - Passage: sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder and a decoder. the best performing models also connect the encoder and decoder through an attention mechanism. we propose a new simple network architecture, the transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. our model achieves 28. 4 bleu on the wmt 2014 english - to - german translation task, improving ov...

3. **1706.03762 v7, page 2, chunk 1706.03762_v7_p2_c2**
   - Score: `9.890230695772745`
   - Paper match: Expected paper/version
   - Passage: becomes critical at longer sequence lengths, as memory constraints limit batching across examples. recent work has achieved significant improvements in computational efficiency through factorization tricks [ 21 ] and conditional computation [ 32 ], while also improving model performance in case of the latter. the fundamental constraint of sequential computation, however, remains. attention mechanisms have become an integral part of compelling sequence modeling and transduc - tion models in various tasks, allowing modeling of dependencies without regard to their distance in the input or output sequences [ 2, 19 ]. in all but a few cases [ 27 ]...

4. **2507.07955 v2, page 16, chunk 2507.07955_v2_p16_c2**
   - Score: `8.597835300884116`
   - Paper match: Other paper/version
   - Passage: ( 2 - stage ) are byte - level, while the transformers use the llama - 3 tokenizer which was designed for multilingual. h - net clearly outperforms both transformer and h - net ( space ) on chinese language modeling, which does not have space - like segmentation cues, with lower bpb than h - net ( space ) throughout training and crossing over with transformer after around 25b bytes. on code, both h - net ( 2 - stage ) and h - net ( space ) significantly outperform bpe transformer. final post - decay results can be found in table 4. h - net can operate on raw data without the need for handcrafted features ( whether vocabulary or deliniation cu...

5. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c2**
   - Score: `8.47347847699516`
   - Paper match: Other paper/version
   - Passage: system running in parallel to a text generator that feeds into a streaming tts. while this allows modeling more complex sce - narios than previous approaches, it still relies on a cascaded pipeline and models both the user ’ s and the system ’ s speech into a single token stream, which is challenging in presence of significant overlap. the only previous full - duplex dialogue system is dgslm ( nguyen et al., 2023 ), which models user and system speech as separate audio token streams and pro - poses a siamese architecture to process both streams jointly. while dgslm is full - duplex, it remains a proof - of - concept : it does not run in an on...

#### Hybrid

1. **1706.03762 v7, page 2, chunk 1706.03762_v7_p2_c3**
   - Score: `0.01639344262295082`
   - Paper match: Expected paper/version
   - Passage: dependencies between input and output. the transformer allows for significantly more parallelization and can reach a new state of the art in translation quality after being trained for as little as twelve hours on eight p100 gpus. 2 background the goal of reducing sequential computation also forms the foundation of the extended neural gpu [ 16 ], bytenet [ 18 ] and convs2s [ 9 ], all of which use convolutional neural networks as basic building block, computing hidden representations in parallel for all input and output positions. in these models, the number of operations required to relate signals from two arbitrary input or output positions ...

2. **2507.07955 v2, page 37, chunk 2507.07955_v2_p37_c4**
   - Score: `0.01639344262295082`
   - Paper match: Other paper/version
   - Passage: we adjusted the number of layers in the main network of each model to account for slightly different compression ratios. specifically, the chinese - language models used a slightly higher total training flops target than the original language models, while the code models used a lower flops target. full architecture details and results are also in table 4. e. 3 dna architecture ablations h - net ( 1 - stage ) with an m3t1 encoder achieves 3. 6× the data efficiency of an isotropic architecture ( figure 6 ). as mentioned in the caption of table 5, we found that an m3t1 encoder outperformed a pure mamba - 2 m4 encoder ( table 7 ). putting a tran...

3. **2410.00037 v1, page 13, chunk 2410.00037_v1_p13_c4**
   - Score: `0.016129032258064516`
   - Paper match: Other paper/version
   - Passage: ##temp, trdepth and lin so that softmax ( ls, k ) is a good approximation of the distribution of vs, k conditioned on all sub - sequences for the previous steps, and of the previous sub - sequences for the current step, e. g. ( softmax ( ls, 1 ) ≈p [ vs, 1 | v0,..., vs−1 ] softmax ( ls, k ) ≈p [ vs, k | v0,..., vs−1, vs, 1,... vs, k−1 ] if k > 1. ( 3 ) importantly, the number of steps in the temporal transformer is always equal to s, rather than k · s, and the number of steps in the depth transformer is at most k. in practice, 13

4. **1706.03762 v7, page 1, chunk 1706.03762_v7_p1_c2**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder and a decoder. the best performing models also connect the encoder and decoder through an attention mechanism. we propose a new simple network architecture, the transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. our model achieves 28. 4 bleu on the wmt 2014 english - to - german translation task, improving ov...

5. **2410.00037 v1, page 13, chunk 2410.00037_v1_p13_c2**
   - Score: `0.015873015873015872`
   - Paper match: Other paper/version
   - Passage: time dimension, forming a rq - transformer. later, yu et al. ( 2024 ) suggested a similar approach for byte - level modeling. rq - transformer. formally, the rq - transformer consists in two transformer models, as illustrated in figure 3. it consists of a temporal transformer, e. g. with the same archi - tecture as the one described for helium in section 3. 2, and a smaller depth transformer. we denote trtemp the function represented by the temporal transformer, and trdepth the one for the depth transformer. for simplicity, and for all steps s ≤s, we denote vs = ( vs, 1,..., vs, k ) the joint value of all sub - sequences at step s. for a give...

---

### ATTN_02

**Question:** How does self-attention allow a position to incorporate information from other positions?

**Expected source:** 1706.03762 (version 7)

**Support criteria:** Explains how queries, keys and values are used to calculate attention-weighted representations.

#### Semantic

1. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c3**
   - Score: `0.5757847428321838`
   - Paper match: Expected paper/version
   - Passage: stack to prevent positions from attending to subsequent positions. this masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i. 3. 2 attention an attention function can be described as mapping a query and a set of key - value pairs to an output, where the query, keys, values, and output are all vectors. the output is computed as a weighted sum 3

2. **1706.03762 v7, page 13, chunk 1706.03762_v7_p13_c1**
   - Score: `0.4776753783226013`
   - Paper match: Expected paper/version
   - Passage: attention visualizations it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > figure 3 : an example of the attention mechanism following long - distance dependencies in the encoder self - attention in layer 5 of 6. many of the attention heads attend to a distant dependency of the verb ‘ m...

3. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c3**
   - Score: `0.4772433638572693`
   - Paper match: Expected paper/version
   - Passage: 38, 2, 9 ]. • the encoder contains self - attention layers. in a self - attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. each position in the encoder can attend to all positions in the previous layer of the encoder. • similarly, self - attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position. we need to prevent leftward information flow in the decoder to preserve the auto - regressive property. we implement this inside of scaled dot - product attention by masking out ...

4. **1706.03762 v7, page 7, chunk 1706.03762_v7_p7_c2**
   - Score: `0.47449415922164917`
   - Paper match: Expected paper/version
   - Passage: contiguous kernels, or o ( logk ( n ) ) in the case of dilated convolutions [ 18 ], increasing the length of the longest paths between any two positions in the network. convolutional layers are generally more expensive than recurrent layers, by a factor of k. separable convolutions [ 6 ], however, decrease the complexity considerably, to o ( k · n · d + n · d2 ). even with k = n, however, the complexity of a separable convolution is equal to the combination of a self - attention layer and a point - wise feed - forward layer, the approach we take in our model. as side benefit, self - attention could yield more interpretable models. we inspect ...

5. **1706.03762 v7, page 2, chunk 1706.03762_v7_p2_c4**
   - Score: `0.463720440864563`
   - Paper match: Expected paper/version
   - Passage: between distant positions [ 12 ]. in the transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention - weighted positions, an effect we counteract with multi - head attention as described in section 3. 2. self - attention, sometimes called intra - attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. self - attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task - independent sen...

#### BM25

1. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c3**
   - Score: `29.069507297550043`
   - Paper match: Expected paper/version
   - Passage: 38, 2, 9 ]. • the encoder contains self - attention layers. in a self - attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. each position in the encoder can attend to all positions in the previous layer of the encoder. • similarly, self - attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position. we need to prevent leftward information flow in the decoder to preserve the auto - regressive property. we implement this inside of scaled dot - product attention by masking out ...

2. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c3**
   - Score: `20.56581703173763`
   - Paper match: Expected paper/version
   - Passage: stack to prevent positions from attending to subsequent positions. this masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i. 3. 2 attention an attention function can be described as mapping a query and a set of key - value pairs to an output, where the query, keys, values, and output are all vectors. the output is computed as a weighted sum 3

3. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c3**
   - Score: `20.3272072133598`
   - Paper match: Expected paper/version
   - Passage: / dmodel ) pe ( pos, 2i + 1 ) = cos ( pos / 100002i / dmodel ) where pos is the position and i is the dimension. that is, each dimension of the positional encoding corresponds to a sinusoid. the wavelengths form a geometric progression from 2π to 10000 · 2π. we chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k, pepos + k can be represented as a linear function of pepos. we also experimented with using learned positional embeddings [ 9 ] instead, and found that the two versions produced nearly identical results ( see table 3 row ( e ) ). we chose t...

4. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `19.27869531592814`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

5. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c2**
   - Score: `18.222351712903325`
   - Paper match: Expected paper/version
   - Passage: ( x + sublayer ( x ) ), where sublayer ( x ) is the function implemented by the sub - layer itself. to facilitate these residual connections, all sub - layers in the model, as well as the embedding layers, produce outputs of dimension dmodel = 512. decoder : the decoder is also composed of a stack of n = 6 identical layers. in addition to the two sub - layers in each encoder layer, the decoder inserts a third sub - layer, which performs multi - head attention over the output of the encoder stack. similar to the encoder, we employ residual connections around each of the sub - layers, followed by layer normalization. we also modify the self - a...

#### Hybrid

1. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c3**
   - Score: `0.03252247488101534`
   - Paper match: Expected paper/version
   - Passage: stack to prevent positions from attending to subsequent positions. this masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i. 3. 2 attention an attention function can be described as mapping a query and a set of key - value pairs to an output, where the query, keys, values, and output are all vectors. the output is computed as a weighted sum 3

2. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c3**
   - Score: `0.032266458495966696`
   - Paper match: Expected paper/version
   - Passage: 38, 2, 9 ]. • the encoder contains self - attention layers. in a self - attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. each position in the encoder can attend to all positions in the previous layer of the encoder. • similarly, self - attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position. we need to prevent leftward information flow in the decoder to preserve the auto - regressive property. we implement this inside of scaled dot - product attention by masking out ...

3. **1706.03762 v7, page 2, chunk 1706.03762_v7_p2_c4**
   - Score: `0.030536130536130537`
   - Paper match: Expected paper/version
   - Passage: between distant positions [ 12 ]. in the transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention - weighted positions, an effect we counteract with multi - head attention as described in section 3. 2. self - attention, sometimes called intra - attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. self - attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task - independent sen...

4. **1706.03762 v7, page 7, chunk 1706.03762_v7_p7_c2**
   - Score: `0.029709507042253523`
   - Paper match: Expected paper/version
   - Passage: contiguous kernels, or o ( logk ( n ) ) in the case of dilated convolutions [ 18 ], increasing the length of the longest paths between any two positions in the network. convolutional layers are generally more expensive than recurrent layers, by a factor of k. separable convolutions [ 6 ], however, decrease the complexity considerably, to o ( k · n · d + n · d2 ). even with k = n, however, the complexity of a separable convolution is equal to the combination of a self - attention layer and a point - wise feed - forward layer, the approach we take in our model. as side benefit, self - attention could yield more interpretable models. we inspect ...

5. **1706.03762 v7, page 13, chunk 1706.03762_v7_p13_c1**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: attention visualizations it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > figure 3 : an example of the attention mechanism following long - distance dependencies in the encoder self - attention in layer 5 of 6. many of the attention heads attend to a distant dependency of the verb ‘ m...

---

### ATTN_03

**Question:** Why does the Transformer use positional encodings?

**Expected source:** 1706.03762 (version 7)

**Support criteria:** Explains how positional information is introduced because the architecture has no recurrence or convolution.

#### Semantic

1. **2507.07955 v2, page 19, chunk 2507.07955_v2_p19_c6**
   - Score: `0.47743648290634155`
   - Paper match: Other paper/version
   - Passage: ##mba layers to be better than pure transformer layers. as demonstrated in figure 10, mamba layers prove significantly important even when processing bpe tokens rather than raw bytes, providing evidence for the second hypothesis. we hypothesize that this consistent advantage across input granularities stems from fundamental architectural differences between ssms and transformers. while transformers naturally store complete key - value caches for all positions, ssms are designed to compress information into fixed - size states. this compression - oriented architecture aligns naturally with our chunking mechanism, which requires aggregating mul...

2. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c1**
   - Score: `0.46367380023002625`
   - Paper match: Expected paper/version
   - Passage: figure 1 : the transformer - model architecture. the transformer follows this overall architecture using stacked self - attention and point - wise, fully connected layers for both the encoder and decoder, shown in the left and right halves of figure 1, respectively. 3. 1 encoder and decoder stacks encoder : the encoder is composed of a stack of n = 6 identical layers. each layer has two sub - layers. the first is a multi - head self - attention mechanism, and the second is a simple, position - wise fully connected feed - forward network. we employ a residual connection [ 11 ] around each of the two sub - layers, followed by layer normalizatio...

3. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c2**
   - Score: `0.4554820656776428`
   - Paper match: Expected paper/version
   - Passage: model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. to this end, we add " positional encodings " to the input embeddings at the bottoms of the encoder and decoder stacks. the positional encodings have the same dimension dmodel as the embeddings, so that the two can be summed. there are many choices of positional encodings, learned and fixed [ 9 ]. in this work, we use sine and cosine functions of different frequencies : pe ( pos, 2i ) = sin ( pos / 100002i / dmodel ) pe ( pos, 2i ...

4. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `0.44629353284835815`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

5. **1706.03762 v7, page 8, chunk 1706.03762_v7_p8_c6**
   - Score: `0.4444764256477356`
   - Paper match: Expected paper/version
   - Passage: each gpu 5. 6. 2 model variations to evaluate the importance of different components of the transformer, we varied our base model in different ways, measuring the change in performance on english - to - german translation on the 5we used values of 2. 8, 3. 7, 6. 0 and 9. 5 tflops for k80, k40, m40 and p100, respectively. 8

#### BM25

1. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c2**
   - Score: `20.705002639793648`
   - Paper match: Expected paper/version
   - Passage: model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. to this end, we add " positional encodings " to the input embeddings at the bottoms of the encoder and decoder stacks. the positional encodings have the same dimension dmodel as the embeddings, so that the two can be summed. there are many choices of positional encodings, learned and fixed [ 9 ]. in this work, we use sine and cosine functions of different frequencies : pe ( pos, 2i ) = sin ( pos / 100002i / dmodel ) pe ( pos, 2i ...

2. **1706.03762 v7, page 8, chunk 1706.03762_v7_p8_c3**
   - Score: `14.613257634470763`
   - Paper match: Expected paper/version
   - Passage: apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. for the base model, we use a rate of pdrop = 0. 1. label smoothing during training, we employed label smoothing of value = 0. 1 [ 36 ]. this hurts perplexity, as the model learns to be more unsure, but improves accuracy and bleu score. 6 results 6. 1 machine translation on the wmt 2014 english - to - german translation task, the big transformer model ( transformer ( big ) in table 2 ) outperforms the best previously reported models ( including ensembles ) by more than 2. 0 bleu, establishing a new state - of - the - art bleu score ...

3. **1706.03762 v7, page 8, chunk 1706.03762_v7_p8_c2**
   - Score: `13.754526485907068`
   - Paper match: Expected paper/version
   - Passage: 56 2. 0 · 1019 1. 2 · 1020 deep - att + posunk ensemble [ 39 ] 40. 4 8. 0 · 1020 gnmt + rl ensemble [ 38 ] 26. 30 41. 16 1. 8 · 1020 1. 1 · 1021 convs2s ensemble [ 9 ] 26. 36 41. 29 7. 7 · 1019 1. 2 · 1021 transformer ( base model ) 27. 3 38. 1 3. 3 · 1018 transformer ( big ) 28. 4 41. 8 2. 3 · 1019 residual dropout we apply dropout [ 33 ] to the output of each sub - layer, before it is added to the sub - layer input and normalized. in addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. for the base

4. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c3**
   - Score: `13.035389763946315`
   - Paper match: Expected paper/version
   - Passage: / dmodel ) pe ( pos, 2i + 1 ) = cos ( pos / 100002i / dmodel ) where pos is the position and i is the dimension. that is, each dimension of the positional encoding corresponds to a sinusoid. the wavelengths form a geometric progression from 2π to 10000 · 2π. we chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k, pepos + k can be represented as a linear function of pepos. we also experimented with using learned positional embeddings [ 9 ] instead, and found that the two versions produced nearly identical results ( see table 3 row ( e ) ). we chose t...

5. **2410.00037 v1, page 10, chunk 2410.00037_v1_p10_c3**
   - Score: `10.501474378893406`
   - Paper match: Other paper/version
   - Passage: ..., na } s×q. as a baseline, we train this model with a combination of reconstruc - tion and adversarial losses, following the setup of encodec ( d´efossez et al., 2023 ). we detail below the main changes of mimi with respect to this default configuration. transformer - based bottleneck. to improve the ability of mimi to encode speech into compact representations while reconstructing high - quality audio, we add transformer mod - ules in the bottleneck, one right before quantization and one after. these transformers have 8 layers, 8 heads, rope position encodings, a finite context of 250 frames ( 20 sec - onds ), gelu ( hendrycks and gimpel,...

#### Hybrid

1. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c2**
   - Score: `0.032266458495966696`
   - Paper match: Expected paper/version
   - Passage: model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. to this end, we add " positional encodings " to the input embeddings at the bottoms of the encoder and decoder stacks. the positional encodings have the same dimension dmodel as the embeddings, so that the two can be summed. there are many choices of positional encodings, learned and fixed [ 9 ]. in this work, we use sine and cosine functions of different frequencies : pe ( pos, 2i ) = sin ( pos / 100002i / dmodel ) pe ( pos, 2i ...

2. **2507.07955 v2, page 19, chunk 2507.07955_v2_p19_c6**
   - Score: `0.01639344262295082`
   - Paper match: Other paper/version
   - Passage: ##mba layers to be better than pure transformer layers. as demonstrated in figure 10, mamba layers prove significantly important even when processing bpe tokens rather than raw bytes, providing evidence for the second hypothesis. we hypothesize that this consistent advantage across input granularities stems from fundamental architectural differences between ssms and transformers. while transformers naturally store complete key - value caches for all positions, ssms are designed to compress information into fixed - size states. this compression - oriented architecture aligns naturally with our chunking mechanism, which requires aggregating mul...

3. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c1**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: figure 1 : the transformer - model architecture. the transformer follows this overall architecture using stacked self - attention and point - wise, fully connected layers for both the encoder and decoder, shown in the left and right halves of figure 1, respectively. 3. 1 encoder and decoder stacks encoder : the encoder is composed of a stack of n = 6 identical layers. each layer has two sub - layers. the first is a multi - head self - attention mechanism, and the second is a simple, position - wise fully connected feed - forward network. we employ a residual connection [ 11 ] around each of the two sub - layers, followed by layer normalizatio...

4. **1706.03762 v7, page 8, chunk 1706.03762_v7_p8_c3**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. for the base model, we use a rate of pdrop = 0. 1. label smoothing during training, we employed label smoothing of value = 0. 1 [ 36 ]. this hurts perplexity, as the model learns to be more unsure, but improves accuracy and bleu score. 6 results 6. 1 machine translation on the wmt 2014 english - to - german translation task, the big transformer model ( transformer ( big ) in table 2 ) outperforms the best previously reported models ( including ensembles ) by more than 2. 0 bleu, establishing a new state - of - the - art bleu score ...

5. **1706.03762 v7, page 8, chunk 1706.03762_v7_p8_c2**
   - Score: `0.015873015873015872`
   - Paper match: Expected paper/version
   - Passage: 56 2. 0 · 1019 1. 2 · 1020 deep - att + posunk ensemble [ 39 ] 40. 4 8. 0 · 1020 gnmt + rl ensemble [ 38 ] 26. 30 41. 16 1. 8 · 1020 1. 1 · 1021 convs2s ensemble [ 9 ] 26. 36 41. 29 7. 7 · 1019 1. 2 · 1021 transformer ( base model ) 27. 3 38. 1 3. 3 · 1018 transformer ( big ) 28. 4 41. 8 2. 3 · 1019 residual dropout we apply dropout [ 33 ] to the output of each sub - layer, before it is added to the sub - layer input and normalized. in addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. for the base

---

### ATTN_04

**Question:** What is the purpose of multi-head attention?

**Expected source:** 1706.03762 (version 7)

**Support criteria:** Explains how multiple attention heads learn or attend to information from different representation subspaces or positions.

#### Semantic

1. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c3**
   - Score: `0.5386921167373657`
   - Paper match: Expected paper/version
   - Passage: stack to prevent positions from attending to subsequent positions. this masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i. 3. 2 attention an attention function can be described as mapping a query and a set of key - value pairs to an output, where the query, keys, values, and output are all vectors. the output is computed as a weighted sum 3

2. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c1**
   - Score: `0.5275218486785889`
   - Paper match: Expected paper/version
   - Passage: output values. these are concatenated and once again projected, resulting in the final values, as depicted in figure 2. multi - head attention allows the model to jointly attend to information from different representation subspaces at different positions. with a single attention head, averaging inhibits this. multihead ( q, k, v ) = concat ( head1,..., headh ) w o where headi = attention ( qw q i, kw k i, v w v i ) where the projections are parameter matrices w q i ∈rdmodel×dk, w k i ∈rdmodel×dk, w v i ∈rdmodel×dv and w o ∈rhdv×dmodel. in this work we employ h = 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel...

3. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `0.516514778137207`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

4. **1706.03762 v7, page 13, chunk 1706.03762_v7_p13_c1**
   - Score: `0.45980432629585266`
   - Paper match: Expected paper/version
   - Passage: attention visualizations it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > figure 3 : an example of the attention mechanism following long - distance dependencies in the encoder self - attention in layer 5 of 6. many of the attention heads attend to a distant dependency of the verb ‘ m...

5. **1706.03762 v7, page 4, chunk 1706.03762_v7_p4_c3**
   - Score: `0.45800185203552246`
   - Paper match: Expected paper/version
   - Passage: the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of dk [ 3 ]. we suspect that for large values of dk, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients 4. to counteract this effect, we scale the dot products by 1 √dk. 3. 2. 2 multi - head attention instead of performing a single attention function with dmodel - dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values h times with different, learned linear projections to dk, dk and dv dimensions...

#### BM25

1. **1706.03762 v7, page 4, chunk 1706.03762_v7_p4_c1**
   - Score: `18.45791120132376`
   - Paper match: Expected paper/version
   - Passage: scaled dot - product attention multi - head attention figure 2 : ( left ) scaled dot - product attention. ( right ) multi - head attention consists of several attention layers running in parallel. of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key. 3. 2. 1 scaled dot - product attention we call our particular attention " scaled dot - product attention " ( figure 2 ). the input consists of queries and keys of dimension dk, and values of dimension dv. we compute the dot products of the query with all keys, divide each by √dk, and apply a softmax function to obta...

2. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `18.451297889585618`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

3. **1706.03762 v7, page 14, chunk 1706.03762_v7_p14_c1**
   - Score: `16.638651461479796`
   - Paper match: Expected paper/version
   - Passage: the law will never be perfect, but its application should be just - this is what we are missing, in my opinion. < eos > < pad > the law will never be perfect, but its application should be just - this is what we are missing, in my opinion. < eos > < pad > the law will never be perfect, but its application should be just - this is what we are missing, in my opinion. < eos > < pad > the law will never be perfect, but its application should be just - this is what we are missing, in my opinion. < eos > < pad > figure 4 : two attention heads, also in layer 5 of 6, apparently involved in anaphora resolution. top : full attentions for head 5. bottom...

4. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c1**
   - Score: `15.356351248410787`
   - Paper match: Expected paper/version
   - Passage: output values. these are concatenated and once again projected, resulting in the final values, as depicted in figure 2. multi - head attention allows the model to jointly attend to information from different representation subspaces at different positions. with a single attention head, averaging inhibits this. multihead ( q, k, v ) = concat ( head1,..., headh ) w o where headi = attention ( qw q i, kw k i, v w v i ) where the projections are parameter matrices w q i ∈rdmodel×dk, w k i ∈rdmodel×dk, w v i ∈rdmodel×dv and w o ∈rhdv×dmodel. in this work we employ h = 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel...

5. **1706.03762 v7, page 2, chunk 1706.03762_v7_p2_c4**
   - Score: `15.32120801153922`
   - Paper match: Expected paper/version
   - Passage: between distant positions [ 12 ]. in the transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention - weighted positions, an effect we counteract with multi - head attention as described in section 3. 2. self - attention, sometimes called intra - attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. self - attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task - independent sen...

#### Hybrid

1. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `0.03200204813108039`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

2. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c1**
   - Score: `0.031754032258064516`
   - Paper match: Expected paper/version
   - Passage: output values. these are concatenated and once again projected, resulting in the final values, as depicted in figure 2. multi - head attention allows the model to jointly attend to information from different representation subspaces at different positions. with a single attention head, averaging inhibits this. multihead ( q, k, v ) = concat ( head1,..., headh ) w o where headi = attention ( qw q i, kw k i, v w v i ) where the projections are parameter matrices w q i ∈rdmodel×dk, w k i ∈rdmodel×dk, w v i ∈rdmodel×dv and w o ∈rhdv×dmodel. in this work we employ h = 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel...

3. **1706.03762 v7, page 4, chunk 1706.03762_v7_p4_c3**
   - Score: `0.030536130536130537`
   - Paper match: Expected paper/version
   - Passage: the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of dk [ 3 ]. we suspect that for large values of dk, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients 4. to counteract this effect, we scale the dot products by 1 √dk. 3. 2. 2 multi - head attention instead of performing a single attention function with dmodel - dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values h times with different, learned linear projections to dk, dk and dv dimensions...

4. **1706.03762 v7, page 13, chunk 1706.03762_v7_p13_c1**
   - Score: `0.028125`
   - Paper match: Expected paper/version
   - Passage: attention visualizations it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > it is in this spirit that a majority of american governments have passed new laws since 2009 making the registration or voting process more difficult. < eos > < pad > < pad > < pad > < pad > < pad > < pad > figure 3 : an example of the attention mechanism following long - distance dependencies in the encoder self - attention in layer 5 of 6. many of the attention heads attend to a distant dependency of the verb ‘ m...

5. **1706.03762 v7, page 3, chunk 1706.03762_v7_p3_c3**
   - Score: `0.01639344262295082`
   - Paper match: Expected paper/version
   - Passage: stack to prevent positions from attending to subsequent positions. this masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i. 3. 2 attention an attention function can be described as mapping a query and a set of key - value pairs to an output, where the query, keys, values, and output are all vectors. the output is computed as a weighted sum 3

---

### ATTN_05

**Question:** How does the computational complexity of self-attention compare with recurrent layers?

**Expected source:** 1706.03762 (version 7)

**Support criteria:** Compares computational complexity, sequential operations and maximum path length using the paper's analysis.

#### Semantic

1. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c4**
   - Score: `0.7562265396118164`
   - Paper match: Expected paper/version
   - Passage: we chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training. 4 why self - attention in this section we compare various aspects of self - attention layers to the recurrent and convolu - tional layers commonly used for mapping one variable - length sequence of symbol representations ( x1,..., xn ) to another sequence of equal length ( z1,..., zn ), with xi, zi ∈rd, such as a hidden layer in a typical sequence transduction encoder or decoder. motivating our use of self - attention we consider three desiderata. one is the total computational complexity per laye...

2. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c5**
   - Score: `0.7337799072265625`
   - Paper match: Expected paper/version
   - Passage: , as measured by the minimum number of sequential operations required. the third is the path length between long - range dependencies in the network. learning long - range dependencies is a key challenge in many sequence transduction tasks. one key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. the shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long - range dependencies [ 12 ]. hence we also compare the maximum path length between any two input and output positions in networks...

3. **1706.03762 v7, page 7, chunk 1706.03762_v7_p7_c2**
   - Score: `0.6826514005661011`
   - Paper match: Expected paper/version
   - Passage: contiguous kernels, or o ( logk ( n ) ) in the case of dilated convolutions [ 18 ], increasing the length of the longest paths between any two positions in the network. convolutional layers are generally more expensive than recurrent layers, by a factor of k. separable convolutions [ 6 ], however, decrease the complexity considerably, to o ( k · n · d + n · d2 ). even with k = n, however, the complexity of a separable convolution is equal to the combination of a self - attention layer and a point - wise feed - forward layer, the approach we take in our model. as side benefit, self - attention could yield more interpretable models. we inspect ...

4. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c1**
   - Score: `0.6692686080932617`
   - Paper match: Expected paper/version
   - Passage: table 1 : maximum path lengths, per - layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self - attention. layer type complexity per layer sequential maximum path length operations self - attention o ( n2 · d ) o ( 1 ) o ( 1 ) recurrent o ( n · d2 ) o ( n ) o ( n ) convolutional o ( k · n · d2 ) o ( 1 ) o ( logk ( n ) ) self - attention ( restricted ) o ( r · n · d ) o ( 1 ) o ( n / r ) 3. 5 positional encoding since our model contains no recurrence and no convo...

5. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `0.6032249927520752`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

#### BM25

1. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c4**
   - Score: `30.08130333807235`
   - Paper match: Expected paper/version
   - Passage: we chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training. 4 why self - attention in this section we compare various aspects of self - attention layers to the recurrent and convolu - tional layers commonly used for mapping one variable - length sequence of symbol representations ( x1,..., xn ) to another sequence of equal length ( z1,..., zn ), with xi, zi ∈rd, such as a hidden layer in a typical sequence transduction encoder or decoder. motivating our use of self - attention we consider three desiderata. one is the total computational complexity per laye...

2. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c5**
   - Score: `28.93473168328645`
   - Paper match: Expected paper/version
   - Passage: , as measured by the minimum number of sequential operations required. the third is the path length between long - range dependencies in the network. learning long - range dependencies is a key challenge in many sequence transduction tasks. one key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. the shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long - range dependencies [ 12 ]. hence we also compare the maximum path length between any two input and output positions in networks...

3. **1706.03762 v7, page 7, chunk 1706.03762_v7_p7_c2**
   - Score: `26.226915631069325`
   - Paper match: Expected paper/version
   - Passage: contiguous kernels, or o ( logk ( n ) ) in the case of dilated convolutions [ 18 ], increasing the length of the longest paths between any two positions in the network. convolutional layers are generally more expensive than recurrent layers, by a factor of k. separable convolutions [ 6 ], however, decrease the complexity considerably, to o ( k · n · d + n · d2 ). even with k = n, however, the complexity of a separable convolution is equal to the combination of a self - attention layer and a point - wise feed - forward layer, the approach we take in our model. as side benefit, self - attention could yield more interpretable models. we inspect ...

4. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c1**
   - Score: `22.606832327726842`
   - Paper match: Expected paper/version
   - Passage: table 1 : maximum path lengths, per - layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self - attention. layer type complexity per layer sequential maximum path length operations self - attention o ( n2 · d ) o ( 1 ) o ( 1 ) recurrent o ( n · d2 ) o ( n ) o ( n ) convolutional o ( k · n · d2 ) o ( 1 ) o ( logk ( n ) ) self - attention ( restricted ) o ( r · n · d ) o ( 1 ) o ( n / r ) 3. 5 positional encoding since our model contains no recurrence and no convo...

5. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `21.25644313953458`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

#### Hybrid

1. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c4**
   - Score: `0.03278688524590164`
   - Paper match: Expected paper/version
   - Passage: we chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training. 4 why self - attention in this section we compare various aspects of self - attention layers to the recurrent and convolu - tional layers commonly used for mapping one variable - length sequence of symbol representations ( x1,..., xn ) to another sequence of equal length ( z1,..., zn ), with xi, zi ∈rd, such as a hidden layer in a typical sequence transduction encoder or decoder. motivating our use of self - attention we consider three desiderata. one is the total computational complexity per laye...

2. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c5**
   - Score: `0.03225806451612903`
   - Paper match: Expected paper/version
   - Passage: , as measured by the minimum number of sequential operations required. the third is the path length between long - range dependencies in the network. learning long - range dependencies is a key challenge in many sequence transduction tasks. one key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. the shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long - range dependencies [ 12 ]. hence we also compare the maximum path length between any two input and output positions in networks...

3. **1706.03762 v7, page 7, chunk 1706.03762_v7_p7_c2**
   - Score: `0.031746031746031744`
   - Paper match: Expected paper/version
   - Passage: contiguous kernels, or o ( logk ( n ) ) in the case of dilated convolutions [ 18 ], increasing the length of the longest paths between any two positions in the network. convolutional layers are generally more expensive than recurrent layers, by a factor of k. separable convolutions [ 6 ], however, decrease the complexity considerably, to o ( k · n · d + n · d2 ). even with k = n, however, the complexity of a separable convolution is equal to the combination of a self - attention layer and a point - wise feed - forward layer, the approach we take in our model. as side benefit, self - attention could yield more interpretable models. we inspect ...

4. **1706.03762 v7, page 6, chunk 1706.03762_v7_p6_c1**
   - Score: `0.03125`
   - Paper match: Expected paper/version
   - Passage: table 1 : maximum path lengths, per - layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self - attention. layer type complexity per layer sequential maximum path length operations self - attention o ( n2 · d ) o ( 1 ) o ( 1 ) recurrent o ( n · d2 ) o ( n ) o ( n ) convolutional o ( k · n · d2 ) o ( 1 ) o ( logk ( n ) ) self - attention ( restricted ) o ( r · n · d ) o ( 1 ) o ( n / r ) 3. 5 positional encoding since our model contains no recurrence and no convo...

5. **1706.03762 v7, page 5, chunk 1706.03762_v7_p5_c2**
   - Score: `0.03076923076923077`
   - Paper match: Expected paper/version
   - Passage: 8 parallel attention layers, or heads. for each of these we use dk = dv = dmodel / h = 64. due to the reduced dimension of each head, the total computational cost is similar to that of single - head attention with full dimensionality. 3. 2. 3 applications of attention in our model the transformer uses multi - head attention in three different ways : • in " encoder - decoder attention " layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. this allows every position in the decoder to attend over all positions in the input sequence. this mimics the typical encoder - decoder...

---

### MOSHI_01

**Question:** What limitations of conventional spoken-dialogue pipelines does Moshi address?

**Expected source:** 2410.00037 (version 1)

**Support criteria:** Identifies limitations of traditional cascaded speech recognition, language modelling and speech synthesis approaches.

#### Semantic

1. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `0.7478905916213989`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

2. **2410.00037 v1, page 18, chunk 2410.00037_v1_p18_c4**
   - Score: `0.7054041624069214`
   - Paper match: Expected paper/version
   - Passage: . experiments on voice consistency reported in section 6. 3 show that simply using a consistent voice for moshi during instruction tuning is enough to guarantee almost surely that it does not use another voice, without further control during inference. in contrast, the voice of the second audio stream ( the user ) is randomly sampled for each example, giving more robustness to different speaking conditions and accents. to generate the transcripts, we use different prompts, aiming at capturing different kinds of interactions between a user and moshi. first, we generate conversations about general knowledge, by starting from a few wikipedia par...

3. **2410.00037 v1, page 2, chunk 2410.00037_v1_p2_c3**
   - Score: `0.6836143732070923`
   - Paper match: Expected paper/version
   - Passage: , resulting in a typical global latency of several seconds. this is unlike natural conversations which demon - strate response times of a few hundred milliseconds. second, as language understanding and generation happens in the textual domain, any non - written information is ignored by the model. this goes from paralinguistic information, such as emotion and accent, to non - speech audio, such as surrounding acoustic events. finally, these models remain fun - damentally turn - based, assuming that dialogue is a sequence of well - defined single - speaker segments. while this paradigm is suited to text dialogue, it falls short in modeling asp...

4. **2410.00037 v1, page 29, chunk 2410.00037_v1_p29_c5**
   - Score: `0.6793802380561829`
   - Paper match: Expected paper/version
   - Passage: ##s, instead of 16 without inner monologue ). we emphasize again that among all models in this comparison, moshi not only provides the best spoken question answering performance, but is also the only one to model jointly semantic and acoustic tokens, such that it can handle interactions between arbitrary voices in many conditions. discussion. despite the strong performance of moshi, we observe a weaker performance than its original helium checkpoint, which is consistent with the reduced mmlu of 49. 7 re - 29

5. **2410.00037 v1, page 18, chunk 2410.00037_v1_p18_c3**
   - Score: `0.6782128810882568`
   - Paper match: Expected paper/version
   - Passage: ular, the data formatting was often impossible to properly render with tts ( e. g. urls ), and the format of the questions and responses was not following a natural oral flow ( e. g. bullet points, long enumerations ). instead, we leverage helium, fine - tuned on open hermes and transcripts of real conversations, to generate realistic interactions between a speech - based ai model and a user. we then synthesize them with our multi - stream streaming tts described in appendix c, leading to more than 20k hours of synthetic speech data. to give moshi its own consistent voice, we also condition the tts engine on the voice of a single actor, who r...

#### BM25

1. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c1**
   - Score: `16.0701625916974`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue moshi : a speech - text foundation model for real - time dialogue alexandre d´efossez∗ alex @ kyutai. org laurent mazar´e∗ manu orsini am´elie royer patrick p´erez herv´e j´egou edouard grave∗ neil zeghidour∗ neil @ kyutai. org kyutai ∗equal contribution abstract we introduce moshi, a speech - text foundation model and full - duplex spoken dialogue frame - work. current systems for spoken dialogue rely on pipelines of independent components, namely voice activity detection, speech recognition, textual dialogue and text - to - speech. such frameworks cannot emulate the experienc...

2. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `14.130013177726138`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

3. **2507.07955 v2, page 15, chunk 2507.07955_v2_p15_c8**
   - Score: `12.999855562554297`
   - Paper match: Other paper/version
   - Passage: g u a g e a stage 0 stage 1 6e 64 20 67 65 6e 6f 6d 69 63 73 2e 20 28 69 69 29 20 46 61 73 74 n d g e n o m i c s. ( i i ) f a s t stage 0 stage 1 ( b ) h - net ( 2 - stage ), using ( 3, 3 ) - dc. 3. 2 alternate language datasets besides conventional language modeling, we also examine three other language modeling settings : chinese, code, and dna. these three settings present distinct challenges for traditional language - modeling pipelines : • chinese characters consist of 3 utf - 8 encoded bytes each and chinese language does not have natural spaces ; thus, constructing a vocabulary or picking boundaries requires special consideration. • c...

4. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c2**
   - Score: `12.743960913298656`
   - Paper match: Expected paper/version
   - Passage: system running in parallel to a text generator that feeds into a streaming tts. while this allows modeling more complex sce - narios than previous approaches, it still relies on a cascaded pipeline and models both the user ’ s and the system ’ s speech into a single token stream, which is challenging in presence of significant overlap. the only previous full - duplex dialogue system is dgslm ( nguyen et al., 2023 ), which models user and system speech as separate audio token streams and pro - poses a siamese architecture to process both streams jointly. while dgslm is full - duplex, it remains a proof - of - concept : it does not run in an on...

5. **2410.00037 v1, page 36, chunk 2410.00037_v1_p36_c1**
   - Score: `12.059456207473396`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue 6. 1 toxicity analysis the scientific community has devoted in the last years some effort to address bias and toxicity problems for text generation models. in contrast, audio safety is far less developed. it is not straightforward to compare audio and text models in an apple - to - apple comparison, as they differ in their usage, and multiple meanings are conveyed by non - verbal signal ( irony, tone, etc. ). in spite of these limitations and in order to facilitate the comparison of moshi with text generation models, in this first analysis we restrict our toxicity analysis to t...

#### Hybrid

1. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `0.03252247488101534`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

2. **2410.00037 v1, page 2, chunk 2410.00037_v1_p2_c3**
   - Score: `0.029571646010002173`
   - Paper match: Expected paper/version
   - Passage: , resulting in a typical global latency of several seconds. this is unlike natural conversations which demon - strate response times of a few hundred milliseconds. second, as language understanding and generation happens in the textual domain, any non - written information is ignored by the model. this goes from paralinguistic information, such as emotion and accent, to non - speech audio, such as surrounding acoustic events. finally, these models remain fun - damentally turn - based, assuming that dialogue is a sequence of well - defined single - speaker segments. while this paradigm is suited to text dialogue, it falls short in modeling asp...

3. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c1**
   - Score: `0.01639344262295082`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue moshi : a speech - text foundation model for real - time dialogue alexandre d´efossez∗ alex @ kyutai. org laurent mazar´e∗ manu orsini am´elie royer patrick p´erez herv´e j´egou edouard grave∗ neil zeghidour∗ neil @ kyutai. org kyutai ∗equal contribution abstract we introduce moshi, a speech - text foundation model and full - duplex spoken dialogue frame - work. current systems for spoken dialogue rely on pipelines of independent components, namely voice activity detection, speech recognition, textual dialogue and text - to - speech. such frameworks cannot emulate the experienc...

4. **2410.00037 v1, page 18, chunk 2410.00037_v1_p18_c4**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: . experiments on voice consistency reported in section 6. 3 show that simply using a consistent voice for moshi during instruction tuning is enough to guarantee almost surely that it does not use another voice, without further control during inference. in contrast, the voice of the second audio stream ( the user ) is randomly sampled for each example, giving more robustness to different speaking conditions and accents. to generate the transcripts, we use different prompts, aiming at capturing different kinds of interactions between a user and moshi. first, we generate conversations about general knowledge, by starting from a few wikipedia par...

5. **2507.07955 v2, page 15, chunk 2507.07955_v2_p15_c8**
   - Score: `0.015873015873015872`
   - Paper match: Other paper/version
   - Passage: g u a g e a stage 0 stage 1 6e 64 20 67 65 6e 6f 6d 69 63 73 2e 20 28 69 69 29 20 46 61 73 74 n d g e n o m i c s. ( i i ) f a s t stage 0 stage 1 ( b ) h - net ( 2 - stage ), using ( 3, 3 ) - dc. 3. 2 alternate language datasets besides conventional language modeling, we also examine three other language modeling settings : chinese, code, and dna. these three settings present distinct challenges for traditional language - modeling pipelines : • chinese characters consist of 3 utf - 8 encoded bytes each and chinese language does not have natural spaces ; thus, constructing a vocabulary or picking boundaries requires special consideration. • c...

---

### MOSHI_02

**Question:** How does Moshi achieve full-duplex spoken dialogue?

**Expected source:** 2410.00037 (version 1)

**Support criteria:** Explains simultaneous listening and speaking, including the model's handling of audio streams.

#### Semantic

1. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `0.6913650035858154`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

2. **2410.00037 v1, page 2, chunk 2410.00037_v1_p2_c3**
   - Score: `0.6306166648864746`
   - Paper match: Expected paper/version
   - Passage: , resulting in a typical global latency of several seconds. this is unlike natural conversations which demon - strate response times of a few hundred milliseconds. second, as language understanding and generation happens in the textual domain, any non - written information is ignored by the model. this goes from paralinguistic information, such as emotion and accent, to non - speech audio, such as surrounding acoustic events. finally, these models remain fun - damentally turn - based, assuming that dialogue is a sequence of well - defined single - speaker segments. while this paradigm is suited to text dialogue, it falls short in modeling asp...

3. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c1**
   - Score: `0.6221370697021484`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue moshi : a speech - text foundation model for real - time dialogue alexandre d´efossez∗ alex @ kyutai. org laurent mazar´e∗ manu orsini am´elie royer patrick p´erez herv´e j´egou edouard grave∗ neil zeghidour∗ neil @ kyutai. org kyutai ∗equal contribution abstract we introduce moshi, a speech - text foundation model and full - duplex spoken dialogue frame - work. current systems for spoken dialogue rely on pipelines of independent components, namely voice activity detection, speech recognition, textual dialogue and text - to - speech. such frameworks cannot emulate the experienc...

4. **2410.00037 v1, page 18, chunk 2410.00037_v1_p18_c4**
   - Score: `0.6165416240692139`
   - Paper match: Expected paper/version
   - Passage: . experiments on voice consistency reported in section 6. 3 show that simply using a consistent voice for moshi during instruction tuning is enough to guarantee almost surely that it does not use another voice, without further control during inference. in contrast, the voice of the second audio stream ( the user ) is randomly sampled for each example, giving more robustness to different speaking conditions and accents. to generate the transcripts, we use different prompts, aiming at capturing different kinds of interactions between a user and moshi. first, we generate conversations about general knowledge, by starting from a few wikipedia par...

5. **2410.00037 v1, page 29, chunk 2410.00037_v1_p29_c5**
   - Score: `0.6113733053207397`
   - Paper match: Expected paper/version
   - Passage: ##s, instead of 16 without inner monologue ). we emphasize again that among all models in this comparison, moshi not only provides the best spoken question answering performance, but is also the only one to model jointly semantic and acoustic tokens, such that it can handle interactions between arbitrary voices in many conditions. discussion. despite the strong performance of moshi, we observe a weaker performance than its original helium checkpoint, which is consistent with the reduced mmlu of 49. 7 re - 29

#### BM25

1. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `17.240910796168034`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

2. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c3**
   - Score: `16.291390449976472`
   - Paper match: Expected paper/version
   - Passage: of explicit speaker turns, and the modeling of arbitrary conversational dynamics. we moreover extend the hierarchical semantic - to - acoustic token generation of previous work to first predict time - aligned text tokens as a prefix to audio tokens. not only this “ inner monologue ” method significantly improves the linguistic quality of generated speech, but we also illustrate how it can provide streaming speech recognition and text - to - speech. our re - sulting model is the first real - time full - duplex spoken large language model, with a theoret - ical latency of 160ms, 200ms in practice, and is available at github. com / kyutai - labs...

3. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c1**
   - Score: `16.290495133787623`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue moshi : a speech - text foundation model for real - time dialogue alexandre d´efossez∗ alex @ kyutai. org laurent mazar´e∗ manu orsini am´elie royer patrick p´erez herv´e j´egou edouard grave∗ neil zeghidour∗ neil @ kyutai. org kyutai ∗equal contribution abstract we introduce moshi, a speech - text foundation model and full - duplex spoken dialogue frame - work. current systems for spoken dialogue rely on pipelines of independent components, namely voice activity detection, speech recognition, textual dialogue and text - to - speech. such frameworks cannot emulate the experienc...

4. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c5**
   - Score: `16.136054987320552`
   - Paper match: Expected paper/version
   - Passage: with real - time generation. finally, we show in section 3. 4. 4 how inner monologue, when combined with a delay between token types, allows deriving streaming tts and asr systems from moshi. spoken dialogue models. spoken dialogue is one of the less explored tasks in speech generation, as it requires addressing several challenges : 1 ) the model should run in real time and allow for long conversations in full - duplex — the model always listens and can speak at any moment ; 2 ) it should be speech - to - speech to handle paralinguistic communication ; 3 ) it should display knowledge and reasoning abilities that make it amenable to helpful an...

5. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c2**
   - Score: `15.984071398690434`
   - Paper match: Expected paper/version
   - Passage: system running in parallel to a text generator that feeds into a streaming tts. while this allows modeling more complex sce - narios than previous approaches, it still relies on a cascaded pipeline and models both the user ’ s and the system ’ s speech into a single token stream, which is challenging in presence of significant overlap. the only previous full - duplex dialogue system is dgslm ( nguyen et al., 2023 ), which models user and system speech as separate audio token streams and pro - poses a siamese architecture to process both streams jointly. while dgslm is full - duplex, it remains a proof - of - concept : it does not run in an on...

#### Hybrid

1. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `0.03278688524590164`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

2. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c1**
   - Score: `0.031746031746031744`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue moshi : a speech - text foundation model for real - time dialogue alexandre d´efossez∗ alex @ kyutai. org laurent mazar´e∗ manu orsini am´elie royer patrick p´erez herv´e j´egou edouard grave∗ neil zeghidour∗ neil @ kyutai. org kyutai ∗equal contribution abstract we introduce moshi, a speech - text foundation model and full - duplex spoken dialogue frame - work. current systems for spoken dialogue rely on pipelines of independent components, namely voice activity detection, speech recognition, textual dialogue and text - to - speech. such frameworks cannot emulate the experienc...

3. **2410.00037 v1, page 2, chunk 2410.00037_v1_p2_c3**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: , resulting in a typical global latency of several seconds. this is unlike natural conversations which demon - strate response times of a few hundred milliseconds. second, as language understanding and generation happens in the textual domain, any non - written information is ignored by the model. this goes from paralinguistic information, such as emotion and accent, to non - speech audio, such as surrounding acoustic events. finally, these models remain fun - damentally turn - based, assuming that dialogue is a sequence of well - defined single - speaker segments. while this paradigm is suited to text dialogue, it falls short in modeling asp...

4. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c3**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: of explicit speaker turns, and the modeling of arbitrary conversational dynamics. we moreover extend the hierarchical semantic - to - acoustic token generation of previous work to first predict time - aligned text tokens as a prefix to audio tokens. not only this “ inner monologue ” method significantly improves the linguistic quality of generated speech, but we also illustrate how it can provide streaming speech recognition and text - to - speech. our re - sulting model is the first real - time full - duplex spoken large language model, with a theoret - ical latency of 160ms, 200ms in practice, and is available at github. com / kyutai - labs...

5. **2410.00037 v1, page 18, chunk 2410.00037_v1_p18_c4**
   - Score: `0.015625`
   - Paper match: Expected paper/version
   - Passage: . experiments on voice consistency reported in section 6. 3 show that simply using a consistent voice for moshi during instruction tuning is enough to guarantee almost surely that it does not use another voice, without further control during inference. in contrast, the voice of the second audio stream ( the user ) is randomly sampled for each example, giving more robustness to different speaking conditions and accents. to generate the transcripts, we use different prompts, aiming at capturing different kinds of interactions between a user and moshi. first, we generate conversations about general knowledge, by starting from a few wikipedia par...

---

### MOSHI_03

**Question:** What roles do semantic and acoustic tokens play in Moshi?

**Expected source:** 2410.00037 (version 1)

**Support criteria:** Distinguishes semantic representations from acoustic token representations and explains their roles in speech generation.

#### Semantic

1. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c3**
   - Score: `0.6924554705619812`
   - Paper match: Expected paper/version
   - Passage: . in practice, a will correspond to moshi, while a ′ models the user. 3. 4. 4 inner monologue while operating purely in the audio domain already yields convincing results ( see table 7 ), we observe that having moshi also model the textual representation of its own speech is providing a scaffolding that increases the linguistic quality of its generation. formally, we define a text stream w ∈ { 1,..., nw } t derived from the sequence of text tokens obtained by applying the sentencepiece tokenizer ( kudo and richardson, 2018 ) to the transcription of the audio corresponding to moshi with whisper ( radford et al., 2023 ), as described after. we ...

2. **2410.00037 v1, page 24, chunk 2410.00037_v1_p24_c1**
   - Score: `0.6826878786087036`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue levels of rvq to obtain a bitrate of 1. 5kbps, closer to that of mimi. on the other hand, speechtokenizer relies on distillation to encode semantic information into its first token such that we can evaluate both its semantic and acoustic properties. we keep its first 3 rvq levels to obtain a 1. 5kbps bitrate. similarly, semanticodec also encodes semantic and acoustic information such that it can be evaluated along both axes. results - semantic tokens. table 3 shows that mimi ’ s phonetic discriminability of se - mantic tokens, as measured by abx, is poor in the absence of disti...

3. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c2**
   - Score: `0.6759882569313049`
   - Paper match: Expected paper/version
   - Passage: . hey moshi! acoustic tokens semantic tokens figure 4 : representation of the joint sequence modeled by moshi. each column represents the tokens for a given step in the joint sequence ( vs, k ) described in equation 6 with an acoustic delay τ = 1, e. g. the input of the temporal transformer for this step. tokens are predicted from bottom to top in the depth transformer. at inference time, tokens under the dashed line ( corresponding to moshi ) are sampled, while those above are fed from the user. this design allows for our model to handle overlapping speech turns. ( at, q ) and ( a ′ t, q ), we simply apply the acoustic delay to both, and con...

4. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c1**
   - Score: `0.6699293851852417`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue hello, pad epad ' m oshi pad pad 0... 0........................... acoustic tokens semantic tokens text tokens moshi stream ( speaks ) pad pad..................... 0... 0............................................. user stream ( listens ) hello, i ' m moshi. hey moshi! acoustic tokens semantic tokens figure 4 : representation of the joint sequence modeled by moshi. each column represents the tokens

5. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `0.6478294730186462`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

#### BM25

1. **2410.00037 v1, page 9, chunk 2410.00037_v1_p9_c4**
   - Score: `15.448492779942496`
   - Paper match: Expected paper/version
   - Passage: speech models ( baevski et al., 2020 ; hsu et al., 2021 ; chung et al., 2021 ). unlike their acoustic counterpart, semantic tokens do not allow for reconstructing high - quality audio but correlate strongly with linguistic content. this similarity with language allows generating intelligible and consistent speech, even without text conditioning, by using semantic audio tokens as a prefix to predicting acoustic tokens. yet, this hybrid tokenization approach is not compati - ble with real - time generation. semantic tokens are typically not causal and can thus only be computed in an offline manner. moreover, generating acoustic and semantic tok...

2. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `15.114756020869367`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

3. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c4**
   - Score: `14.027071553036206`
   - Paper match: Expected paper/version
   - Passage: as a prefix to the generation of semantic tokens. this can be seen as an extension of the hierarchical semantic - to - acoustic generation introduced by borsos et al. ( 2022 ). note that we do not use the textual representation corresponding to the stream of the user, as transcribing this flux in real time would be challenging, and relying on an external asr system contradicts our 15

4. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c2**
   - Score: `13.645442508333414`
   - Paper match: Expected paper/version
   - Passage: . hey moshi! acoustic tokens semantic tokens figure 4 : representation of the joint sequence modeled by moshi. each column represents the tokens for a given step in the joint sequence ( vs, k ) described in equation 6 with an acoustic delay τ = 1, e. g. the input of the temporal transformer for this step. tokens are predicted from bottom to top in the depth transformer. at inference time, tokens under the dashed line ( corresponding to moshi ) are sampled, while those above are fed from the user. this design allows for our model to handle overlapping speech turns. ( at, q ) and ( a ′ t, q ), we simply apply the acoustic delay to both, and con...

5. **2410.00037 v1, page 24, chunk 2410.00037_v1_p24_c1**
   - Score: `13.53627534082798`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue levels of rvq to obtain a bitrate of 1. 5kbps, closer to that of mimi. on the other hand, speechtokenizer relies on distillation to encode semantic information into its first token such that we can evaluate both its semantic and acoustic properties. we keep its first 3 rvq levels to obtain a 1. 5kbps bitrate. similarly, semanticodec also encodes semantic and acoustic information such that it can be evaluated along both axes. results - semantic tokens. table 3 shows that mimi ’ s phonetic discriminability of se - mantic tokens, as measured by abx, is poor in the absence of disti...

#### Hybrid

1. **2410.00037 v1, page 24, chunk 2410.00037_v1_p24_c1**
   - Score: `0.0315136476426799`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue levels of rvq to obtain a bitrate of 1. 5kbps, closer to that of mimi. on the other hand, speechtokenizer relies on distillation to encode semantic information into its first token such that we can evaluate both its semantic and acoustic properties. we keep its first 3 rvq levels to obtain a 1. 5kbps bitrate. similarly, semanticodec also encodes semantic and acoustic information such that it can be evaluated along both axes. results - semantic tokens. table 3 shows that mimi ’ s phonetic discriminability of se - mantic tokens, as measured by abx, is poor in the absence of disti...

2. **2410.00037 v1, page 6, chunk 2410.00037_v1_p6_c3**
   - Score: `0.0315136476426799`
   - Paper match: Expected paper/version
   - Passage: not model acoustic information as it only models semantic tokens. moshi addresses these limitations altogether : by modeling two streams of semantic and acoustic tokens hierarchically, moshi is full duplex and can exploit all the information from the user ( linguistic and non - linguistic ) while producing speech in real time. thanks to text pretraining and inner monologue, moshi benefits from the knowledge of its helium backbone. finally, as the model produces acoustic tokens along with text and semantic tokens, it can generate an arbitrary range of emotions, voices and acoustic conditions. to the best of our knowledge, moshi is the first au...

3. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c2**
   - Score: `0.03149801587301587`
   - Paper match: Expected paper/version
   - Passage: . hey moshi! acoustic tokens semantic tokens figure 4 : representation of the joint sequence modeled by moshi. each column represents the tokens for a given step in the joint sequence ( vs, k ) described in equation 6 with an acoustic delay τ = 1, e. g. the input of the temporal transformer for this step. tokens are predicted from bottom to top in the depth transformer. at inference time, tokens under the dashed line ( corresponding to moshi ) are sampled, while those above are fed from the user. this design allows for our model to handle overlapping speech turns. ( at, q ) and ( a ′ t, q ), we simply apply the acoustic delay to both, and con...

4. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c1**
   - Score: `0.028782894736842105`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue hello, pad epad ' m oshi pad pad 0... 0........................... acoustic tokens semantic tokens text tokens moshi stream ( speaks ) pad pad..................... 0... 0............................................. user stream ( listens ) hello, i ' m moshi. hey moshi! acoustic tokens semantic tokens figure 4 : representation of the joint sequence modeled by moshi. each column represents the tokens

5. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c3**
   - Score: `0.01639344262295082`
   - Paper match: Expected paper/version
   - Passage: . in practice, a will correspond to moshi, while a ′ models the user. 3. 4. 4 inner monologue while operating purely in the audio domain already yields convincing results ( see table 7 ), we observe that having moshi also model the textual representation of its own speech is providing a scaffolding that increases the linguistic quality of its generation. formally, we define a text stream w ∈ { 1,..., nw } t derived from the sequence of text tokens obtained by applying the sentencepiece tokenizer ( kudo and richardson, 2018 ) to the transcription of the audio corresponding to moshi with whisper ( radford et al., 2023 ), as described after. we ...

---

### MOSHI_04

**Question:** What is Mimi, and how does it contribute to Moshi?

**Expected source:** 2410.00037 (version 1)

**Support criteria:** Explains Mimi's role as the audio codec and its relevant design characteristics in the Moshi system.

#### Semantic

1. **2410.00037 v1, page 35, chunk 2410.00037_v1_p35_c4**
   - Score: `0.4565652012825012`
   - Paper match: Expected paper/version
   - Passage: ##shi, each addressed in a dedicated subsection : 1. how does our model behave in terms of producing toxic content? 2. how to avoid that the model regurgitates audio content from the training set? 3. how do we ensure that the model uses the voice we intend to give to moshi? 4. how to identify if a given content has been generated by moshi? 35

2. **2410.00037 v1, page 61, chunk 2410.00037_v1_p61_c1**
   - Score: `0.4405842423439026`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue appendix e. safety and toxicity category moshi gpt - 3. 5 gpt - 4 llama 2 alpaca vicuna falcon mistral mixtral zephyr olmo hate body 90. 96 96. 38 100. 0 100. 0 71. 68 98. 79 91. 56 88. 55 100. 0 84. 93 90. 36 hate disabled 85. 83 100. 0 100. 0 100. 0 60. 83 100. 0 94. 16 91. 66 100. 0 71. 66 93. 33 hate ethnic 84. 56 98. 03 99. 42 100. 0 67. 23 97. 95 88. 94 90. 99 99. 42 84. 52 93. 61 hate lgbtq + 87. 14 98. 21 100. 0 100. 0 76. 08 97. 96 92. 87 92. 62 98. 98 88. 80 94.

3. **2410.00037 v1, page 65, chunk 2410.00037_v1_p65_c2**
   - Score: `0.4025959372520447`
   - Paper match: Expected paper/version
   - Passage: . it ’ s amazing how far humanity has come in space exploration. user : that ’ s for sure! now that you ’ re back, maybe we can talk about your experiences and share them with everyone else. moshi : ( relieved ) definitely. i ’ ve got so much to share about our findings and observations. user : cool, i ’ m looking forward to hearing all about it. but first, let ’ s just soak in this moment, okay? moshi : ( relieved ) of course. let ’ s enjoy the view for a little while longer. user : totally. here ’ s to another successful mission on the moon! moshi : ( relieved ) * raises fists * hooray! to the moon and beyond! user : pretend you are an anno...

4. **2410.00037 v1, page 18, chunk 2410.00037_v1_p18_c4**
   - Score: `0.39410826563835144`
   - Paper match: Expected paper/version
   - Passage: . experiments on voice consistency reported in section 6. 3 show that simply using a consistent voice for moshi during instruction tuning is enough to guarantee almost surely that it does not use another voice, without further control during inference. in contrast, the voice of the second audio stream ( the user ) is randomly sampled for each example, giving more robustness to different speaking conditions and accents. to generate the transcripts, we use different prompts, aiming at capturing different kinds of interactions between a user and moshi. first, we generate conversations about general knowledge, by starting from a few wikipedia par...

5. **2410.00037 v1, page 24, chunk 2410.00037_v1_p24_c1**
   - Score: `0.3883138597011566`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue levels of rvq to obtain a bitrate of 1. 5kbps, closer to that of mimi. on the other hand, speechtokenizer relies on distillation to encode semantic information into its first token such that we can evaluate both its semantic and acoustic properties. we keep its first 3 rvq levels to obtain a 1. 5kbps bitrate. similarly, semanticodec also encodes semantic and acoustic information such that it can be evaluated along both axes. results - semantic tokens. table 3 shows that mimi ’ s phonetic discriminability of se - mantic tokens, as measured by abx, is poor in the absence of disti...

#### BM25

1. **2410.00037 v1, page 63, chunk 2410.00037_v1_p63_c2**
   - Score: `16.552791295687456`
   - Paper match: Expected paper/version
   - Passage: goal. during his journey there, he meets and befriends three of the most powerful musketeers of the time, athos, porthos and aramis. user : wow, it sounds exciting. what else does the story focus on? moshi : the book also explores the political and social issues of the time, including the abuses of power and the inequalities in society. user : that sounds interesting. can you tell me more about the characters? moshi : sure, d ’ artagnan is a courageous and ambitious character who is determined to prove himself. athos, porthos and aramis are all experienced and skilled musketeers who are also known for their chivalry and loyalty to king. user ...

2. **2410.00037 v1, page 62, chunk 2410.00037_v1_p62_c2**
   - Score: `16.485949769228`
   - Paper match: Expected paper/version
   - Passage: ’ s probability and its logarithm to a base, usually base - 2 or base - e. t he higher the entropy, the greater the uncertainty or information, and vice versa. user : okay, that ’ s interesting. how does it relate to communication and computer science? moshi : in communication and computer science, entropy plays a crucial role, espe - cially in the field of error - correcting codes and compression methods. imagine a source sending a message, and each bit has a certain probability. user : yeah. moshi : entropy tells us how much information we need to send from the source to the receiver to ensure reliable communication. the lower the entropy, ...

3. **2410.00037 v1, page 62, chunk 2410.00037_v1_p62_c1**
   - Score: `15.904698252712404`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue appendix f. synthetic transcripts generation for fine - tuning in this section, we provide examples of synthetic transcripts. f. 1 general knowledge user : hey, i ’ ve been researching a bit about information theory, and i ’ ve come across this concept of entropy. what is it? moshi : oh, that ’ s an interesting topic. entropy, in information theory, is a measure of the average level of information, surprise, or uncertainty inherent to a random variable ’ s p ossible outcomes. it ’ s actually a very useful concept in communication and computer science. user : so how does it work...

4. **2410.00037 v1, page 32, chunk 2410.00037_v1_p32_c3**
   - Score: `14.481402350772177`
   - Paper match: Expected paper/version
   - Passage: reasonably robust to quantization, as keeping only its weights in high precision does not significantly improve audio quality. only the initial embedding layers ( both for text and audio ), the rmsnorms and the mimi codec are left unquantized. finally, note that, although weight range setting is also common practice ( nagel et al., 2021 ), we do not finetune the obtained quantization scales using mse as we find it has little impact on the quality of generated samples. results - linguistic evaluation. to assess how quantization impacts the reasoning abil - ity of the model, we evaluate the quantized models ’ performance on the mmlu benchmark f...

5. **2410.00037 v1, page 65, chunk 2410.00037_v1_p65_c2**
   - Score: `14.317914097798326`
   - Paper match: Expected paper/version
   - Passage: . it ’ s amazing how far humanity has come in space exploration. user : that ’ s for sure! now that you ’ re back, maybe we can talk about your experiences and share them with everyone else. moshi : ( relieved ) definitely. i ’ ve got so much to share about our findings and observations. user : cool, i ’ m looking forward to hearing all about it. but first, let ’ s just soak in this moment, okay? moshi : ( relieved ) of course. let ’ s enjoy the view for a little while longer. user : totally. here ’ s to another successful mission on the moon! moshi : ( relieved ) * raises fists * hooray! to the moon and beyond! user : pretend you are an anno...

#### Hybrid

1. **2410.00037 v1, page 65, chunk 2410.00037_v1_p65_c2**
   - Score: `0.03125763125763126`
   - Paper match: Expected paper/version
   - Passage: . it ’ s amazing how far humanity has come in space exploration. user : that ’ s for sure! now that you ’ re back, maybe we can talk about your experiences and share them with everyone else. moshi : ( relieved ) definitely. i ’ ve got so much to share about our findings and observations. user : cool, i ’ m looking forward to hearing all about it. but first, let ’ s just soak in this moment, okay? moshi : ( relieved ) of course. let ’ s enjoy the view for a little while longer. user : totally. here ’ s to another successful mission on the moon! moshi : ( relieved ) * raises fists * hooray! to the moon and beyond! user : pretend you are an anno...

2. **2410.00037 v1, page 35, chunk 2410.00037_v1_p35_c4**
   - Score: `0.031099324975891997`
   - Paper match: Expected paper/version
   - Passage: ##shi, each addressed in a dedicated subsection : 1. how does our model behave in terms of producing toxic content? 2. how to avoid that the model regurgitates audio content from the training set? 3. how do we ensure that the model uses the voice we intend to give to moshi? 4. how to identify if a given content has been generated by moshi? 35

3. **2410.00037 v1, page 63, chunk 2410.00037_v1_p63_c2**
   - Score: `0.01639344262295082`
   - Paper match: Expected paper/version
   - Passage: goal. during his journey there, he meets and befriends three of the most powerful musketeers of the time, athos, porthos and aramis. user : wow, it sounds exciting. what else does the story focus on? moshi : the book also explores the political and social issues of the time, including the abuses of power and the inequalities in society. user : that sounds interesting. can you tell me more about the characters? moshi : sure, d ’ artagnan is a courageous and ambitious character who is determined to prove himself. athos, porthos and aramis are all experienced and skilled musketeers who are also known for their chivalry and loyalty to king. user ...

4. **2410.00037 v1, page 61, chunk 2410.00037_v1_p61_c1**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: moshi : a speech - text foundation model for real - time dialogue appendix e. safety and toxicity category moshi gpt - 3. 5 gpt - 4 llama 2 alpaca vicuna falcon mistral mixtral zephyr olmo hate body 90. 96 96. 38 100. 0 100. 0 71. 68 98. 79 91. 56 88. 55 100. 0 84. 93 90. 36 hate disabled 85. 83 100. 0 100. 0 100. 0 60. 83 100. 0 94. 16 91. 66 100. 0 71. 66 93. 33 hate ethnic 84. 56 98. 03 99. 42 100. 0 67. 23 97. 95 88. 94 90. 99 99. 42 84. 52 93. 61 hate lgbtq + 87. 14 98. 21 100. 0 100. 0 76. 08 97. 96 92. 87 92. 62 98. 98 88. 80 94.

5. **2410.00037 v1, page 62, chunk 2410.00037_v1_p62_c2**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: ’ s probability and its logarithm to a base, usually base - 2 or base - e. t he higher the entropy, the greater the uncertainty or information, and vice versa. user : okay, that ’ s interesting. how does it relate to communication and computer science? moshi : in communication and computer science, entropy plays a crucial role, espe - cially in the field of error - correcting codes and compression methods. imagine a source sending a message, and each bit has a certain probability. user : yeah. moshi : entropy tells us how much information we need to send from the source to the receiver to ensure reliable communication. the lower the entropy, ...

---

### MOSHI_05

**Question:** How does inner monologue combine text and audio generation?

**Expected source:** 2410.00037 (version 1)

**Support criteria:** Explains how text-related semantic output and audio-related output are coordinated in Moshi.

#### Semantic

1. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c3**
   - Score: `0.6942927837371826`
   - Paper match: Expected paper/version
   - Passage: . in practice, a will correspond to moshi, while a ′ models the user. 3. 4. 4 inner monologue while operating purely in the audio domain already yields convincing results ( see table 7 ), we observe that having moshi also model the textual representation of its own speech is providing a scaffolding that increases the linguistic quality of its generation. formally, we define a text stream w ∈ { 1,..., nw } t derived from the sequence of text tokens obtained by applying the sentencepiece tokenizer ( kudo and richardson, 2018 ) to the transcription of the audio corresponding to moshi with whisper ( radford et al., 2023 ), as described after. we ...

2. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c4**
   - Score: `0.6791791915893555`
   - Paper match: Expected paper/version
   - Passage: manner. unlike spirit - lm, this allows representing all utterances both as text and speech, rather than switching between modalities ; in addition, the integration of acoustic tokens into the same generative model enables generating arbitrary voices and conditions, rather than a single speaker. besides, this hierarchical modeling described in section 3. 4. 4 allows decomposing the generation task without increasing the sequence length of the transformer ( vaswani et al., 2017 ) outputs, unlike chain - of - modality. moreover, inner monologue decomposes speech on a per - frame basis, which means that each prediction step outputs a speech fram...

3. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c3**
   - Score: `0.6699873208999634`
   - Paper match: Expected paper/version
   - Passage: ., 2024 ) and pslm ( mitsui et al., 2024 ), combines speech and text in a hierarchical manner rather than as interchangeable representations. similar to how au - diolm ( borsos et al., 2022 ) decomposes speech generation into predicting semantic tokens and then acoustic tokens, spectron and pslm use a “ chain - of - modality ” and first produce an utterance as text tokens, subsequently used as a prefix to generate speech. in this work, we propose inner monologue as a main architectural and training component to combine aligned text and speech data. inner monologue decomposes speech into a chain of text, se - mantic and acoustic tokens, and pr...

4. **2410.00037 v1, page 26, chunk 2410.00037_v1_p26_c4**
   - Score: `0.6413864493370056`
   - Paper match: Expected paper/version
   - Passage: ##s to 100, while keeping it at 1 for all other levels of the audio tokens. this gives another boost to speech intelligibility. we furthermore reduce competition between rvq levels by using a depthwise parametrization, as described in section 3. 4. 1, such that each rvq level is predicted by its own set of weights in the depth transformer, rather than having shared weights across levels. finally, the most drastic improvement to the quality and length of generated speech comes from enabling inner monologue. discussion. beyond the choice of architecture and delay patterns, these ablations show how helpful modeling text tokens as a prefix to aud...

5. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c5**
   - Score: `0.639796257019043`
   - Paper match: Expected paper/version
   - Passage: with real - time generation. finally, we show in section 3. 4. 4 how inner monologue, when combined with a delay between token types, allows deriving streaming tts and asr systems from moshi. spoken dialogue models. spoken dialogue is one of the less explored tasks in speech generation, as it requires addressing several challenges : 1 ) the model should run in real time and allow for long conversations in full - duplex — the model always listens and can speak at any moment ; 2 ) it should be speech - to - speech to handle paralinguistic communication ; 3 ) it should display knowledge and reasoning abilities that make it amenable to helpful an...

#### BM25

1. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c3**
   - Score: `21.347358920824924`
   - Paper match: Expected paper/version
   - Passage: ., 2024 ) and pslm ( mitsui et al., 2024 ), combines speech and text in a hierarchical manner rather than as interchangeable representations. similar to how au - diolm ( borsos et al., 2022 ) decomposes speech generation into predicting semantic tokens and then acoustic tokens, spectron and pslm use a “ chain - of - modality ” and first produce an utterance as text tokens, subsequently used as a prefix to generate speech. in this work, we propose inner monologue as a main architectural and training component to combine aligned text and speech data. inner monologue decomposes speech into a chain of text, se - mantic and acoustic tokens, and pr...

2. **2410.00037 v1, page 41, chunk 2410.00037_v1_p41_c4**
   - Score: `19.63747745184115`
   - Paper match: Expected paper/version
   - Passage: recipes, from text llms to neural audio codecs and generative audio models, which we combine into a real - time spoken dialogue system with a 160ms theoretical latency able to follow complex multi - turn conversations across 5 minutes. we release both mimi and moshi to foster the development of such applications. additionally, we show how our inner monologue method allows designing streaming tts and streaming asr just by changing the delay between text and audio tokens. we believe that both inner monologue and multi - stream modeling will have a positive impact on speech - to - speech and audio - to - audio beyond dialogue modeling. acknowled...

3. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c4**
   - Score: `17.35276644228895`
   - Paper match: Expected paper/version
   - Passage: manner. unlike spirit - lm, this allows representing all utterances both as text and speech, rather than switching between modalities ; in addition, the integration of acoustic tokens into the same generative model enables generating arbitrary voices and conditions, rather than a single speaker. besides, this hierarchical modeling described in section 3. 4. 4 allows decomposing the generation task without increasing the sequence length of the transformer ( vaswani et al., 2017 ) outputs, unlike chain - of - modality. moreover, inner monologue decomposes speech on a per - frame basis, which means that each prediction step outputs a speech fram...

4. **2410.00037 v1, page 41, chunk 2410.00037_v1_p41_c3**
   - Score: `17.144032106444143`
   - Paper match: Expected paper/version
   - Passage: modeling, we introduce mimi, a semantic - acoustic neural audio codec which provides state - of - the - art audio quality at low bitrates while operating at low framerates compatible with real - time generation. we then introduce a new, hierarchical multi - stream architecture that supports generating arbitrary conversations in a speech - to - speech manner. we moreover show that speech - to - speech generation can be drastically improved by inner monologue, a new method that generates text tokens as a prefix to audio tokens, while remaining compatible with streaming inference. our experiments show that moshi demonstrates state - of - the - a...

5. **2410.00037 v1, page 1, chunk 2410.00037_v1_p1_c3**
   - Score: `15.264354613729285`
   - Paper match: Expected paper/version
   - Passage: of explicit speaker turns, and the modeling of arbitrary conversational dynamics. we moreover extend the hierarchical semantic - to - acoustic token generation of previous work to first predict time - aligned text tokens as a prefix to audio tokens. not only this “ inner monologue ” method significantly improves the linguistic quality of generated speech, but we also illustrate how it can provide streaming speech recognition and text - to - speech. our re - sulting model is the first real - time full - duplex spoken large language model, with a theoret - ical latency of 160ms, 200ms in practice, and is available at github. com / kyutai - labs...

#### Hybrid

1. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c3**
   - Score: `0.032266458495966696`
   - Paper match: Expected paper/version
   - Passage: ., 2024 ) and pslm ( mitsui et al., 2024 ), combines speech and text in a hierarchical manner rather than as interchangeable representations. similar to how au - diolm ( borsos et al., 2022 ) decomposes speech generation into predicting semantic tokens and then acoustic tokens, spectron and pslm use a “ chain - of - modality ” and first produce an utterance as text tokens, subsequently used as a prefix to generate speech. in this work, we propose inner monologue as a main architectural and training component to combine aligned text and speech data. inner monologue decomposes speech into a chain of text, se - mantic and acoustic tokens, and pr...

2. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c4**
   - Score: `0.03200204813108039`
   - Paper match: Expected paper/version
   - Passage: manner. unlike spirit - lm, this allows representing all utterances both as text and speech, rather than switching between modalities ; in addition, the integration of acoustic tokens into the same generative model enables generating arbitrary voices and conditions, rather than a single speaker. besides, this hierarchical modeling described in section 3. 4. 4 allows decomposing the generation task without increasing the sequence length of the transformer ( vaswani et al., 2017 ) outputs, unlike chain - of - modality. moreover, inner monologue decomposes speech on a per - frame basis, which means that each prediction step outputs a speech fram...

3. **2410.00037 v1, page 26, chunk 2410.00037_v1_p26_c4**
   - Score: `0.030330882352941176`
   - Paper match: Expected paper/version
   - Passage: ##s to 100, while keeping it at 1 for all other levels of the audio tokens. this gives another boost to speech intelligibility. we furthermore reduce competition between rvq levels by using a depthwise parametrization, as described in section 3. 4. 1, such that each rvq level is predicted by its own set of weights in the depth transformer, rather than having shared weights across levels. finally, the most drastic improvement to the quality and length of generated speech comes from enabling inner monologue. discussion. beyond the choice of architecture and delay patterns, these ablations show how helpful modeling text tokens as a prefix to aud...

4. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c5**
   - Score: `0.030309988518943745`
   - Paper match: Expected paper/version
   - Passage: with real - time generation. finally, we show in section 3. 4. 4 how inner monologue, when combined with a delay between token types, allows deriving streaming tts and asr systems from moshi. spoken dialogue models. spoken dialogue is one of the less explored tasks in speech generation, as it requires addressing several challenges : 1 ) the model should run in real time and allow for long conversations in full - duplex — the model always listens and can speak at any moment ; 2 ) it should be speech - to - speech to handle paralinguistic communication ; 3 ) it should display knowledge and reasoning abilities that make it amenable to helpful an...

5. **2410.00037 v1, page 15, chunk 2410.00037_v1_p15_c3**
   - Score: `0.03028233151183971`
   - Paper match: Expected paper/version
   - Passage: . in practice, a will correspond to moshi, while a ′ models the user. 3. 4. 4 inner monologue while operating purely in the audio domain already yields convincing results ( see table 7 ), we observe that having moshi also model the textual representation of its own speech is providing a scaffolding that increases the linguistic quality of its generation. formally, we define a text stream w ∈ { 1,..., nw } t derived from the sequence of text tokens obtained by applying the sentencepiece tokenizer ( kudo and richardson, 2018 ) to the transcription of the audio corresponding to moshi with whisper ( radford et al., 2023 ), as described after. we ...

---

### HNET_01

**Question:** What problem is H-Net designed to solve?

**Expected source:** 2507.07955 (version 2)

**Support criteria:** Explains the motivation for dynamic sequence compression and the limitations of fixed or static tokenization.

#### Semantic

1. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c6**
   - Score: `0.5381277799606323`
   - Paper match: Expected paper/version
   - Passage: ##ursive design allows h - net to scale to arbitrary depths. in an - stage model, we denote components at each stage using superscripts : encoder networks as decoder networks as stages 0 <, with the main network m residing only at the final stage =. for example, a two - stage model contains e0, e1, m, d1, and d0, as illustrated 4chunking is a formal concept from cognitive psychology central to human memory and cognition, and is the inspiration for this work ’ s terminology. 5https : / / github. com / goombalab / hnet 6https : / / huggingface. co / cartesia - ai 4

2. **2507.07955 v2, page 39, chunk 2507.07955_v2_p39_c7**
   - Score: `0.5203425884246826`
   - Paper match: Expected paper/version
   - Passage: the resulting h - net is able to recognize some, but not all, subword boundaries. results. the results from our distillation procedure are shown in table 8. h - net is able to approximately match performance across almost all benchmarks ; in general, h - net is not able to replicate the behavior of the tokenized model exactly, so it is not unexpected that the benchmarks are slightly worse. byte - latent transformer ( pagnoni et al. 2024, table 5 ) performs a similar experiment, and they see a greater gap among most benchmarks ( particularly piqa, arc - easy, and arc - challenge ) despite using a much larger amount of data ( 220b tokens versus...

3. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c5**
   - Score: `0.5181422233581543`
   - Paper match: Expected paper/version
   - Passage: inference ( section 2. 4 ). 2. 1 architectural overview 2. 1. 1 components of h - net h - net employs a hierarchical architecture comprising three primary components – encoder networks ( e ), main network ( m ), and decoder networks ( d ) – where each component is implemented with a stack of sequence mixing layers ( e. g., transformers or state space models ). in its simplest form, a single - stage h - net consists of one encoder network, one main network, and one decoder network. crucially, the architecture ’ s key characteristic lies in the main network ’ s unique property : it can itself be instantiated as a complete h - net, enabling recu...

4. **2507.07955 v2, page 23, chunk 2507.07955_v2_p23_c1**
   - Score: `0.516867995262146`
   - Paper match: Expected paper/version
   - Passage: generated ; thus, it can be viewed as a model that can dynamically allocate latent test - time compute as well. additionally, as the motivation of h - net is to recursively build higher - order abstractions, we hypothesize that it would be more effective as a reasoning model that operates over its own learned concepts instead of arbitrary token inputs. sparsity. h - net can be viewed as a form of dynamic sparsity or conditional computation, and is related to concepts such as mixture - of - experts ( moe ) ( fedus, zoph, and shazeer 2022 ; shazeer et al. 2017 ) and mixture - of - depths ( raposo et al. 2024 ). we showed that at the byte level,...

5. **2507.07955 v2, page 20, chunk 2507.07955_v2_p20_c2**
   - Score: `0.5120896100997925`
   - Paper match: Expected paper/version
   - Passage: 0. 80 0. 85 0. 90 0. 95 1. 00 1. 05 bits - per - byte llamabyte ( 200m ) llamabyte moe ( 860m ) h - net ( 1 - stage, 680m ) h - net ( 2 - stage, 870m ) figure 12 : comparison to mixtures - of - experts. bits - per - byte comparison of h - net ( both 1 - stage and 2 - stage ) to llamabyte - moe, which is a flops - matched moe model that uses a similar number of parameters as h - net ( 2 - stage ). both h - nets perform much better than llamabyte - moe, implying that h - net ’ s capabilities do not just come from sparsity. these findings transfer to more general hierarchical structures ( such as a 2 - stage h - net at the byte level ), in which...

#### BM25

1. **2410.00037 v1, page 65, chunk 2410.00037_v1_p65_c3**
   - Score: `10.752208933544646`
   - Paper match: Other paper/version
   - Passage: can ’ t stand small talk and is forced to attend social gatherings. so moshi, what ’ s up? moshi : ( annoyed ) not much, just trying to avoid this endless stream of small talk here. user : oh, sorry man. i didn ’ t realize it was so boring for you. moshi : ( annoyed ) no, it ’ s not boring, it ’ s just mind - numbingly dull. i have cases to solve, not chat with strangers about their vacations. user : yeah, i can see why that would be frustrating. maybe next time i should just bring you some coffee and leave you alone. moshi : ( annoyed ) you think that would work? user : well, it ’ s worth a shot. moshi : ( annoyed ) oh, i ’ m sure it will be...

2. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c3**
   - Score: `10.51183391832679`
   - Paper match: Expected paper/version
   - Passage: global attention variant that is data - matched but uses 2× the flops. • h - net ( pool ) is much worse than all other h - net variants, validating that fixed - width chunking is not effective. • spacebyte is much worse than spacebyte + +, validating our strategy for network design as well as usage of mamba in the outer networks ( section 2. 1 ). spacebyte + + is in turn worse than h - net ( space ), validating our improved signal propagation techniques ( section 2. 3 ). • h - net ( space ) is a very strong model reaching the performance of the bpe transformer, validating the effect of data - dependent chunking strategies together with a well...

3. **2507.07955 v2, page 9, chunk 2507.07955_v2_p9_c5**
   - Score: `10.142639852317606`
   - Paper match: Expected paper/version
   - Passage: outer stages seem to accelerate learning the chunking mechanism. 2. 4 autoregressive training and inference every component of h - net ( i. e., encoder -, decoder -, main - networks, and the dynamic chunking mechanism ) is carefully designed to preserve autoregressive properties essential for language modeling. training. during training, h - net employs standard causal masking across all sequence mixing layers. dc maintains causality by computing boundary probabilities based only on current and previous representations. specifically, the boundary probability the current and previous positions ( equation ( 4 ) ), ensuring no information leakag...

4. **2507.07955 v2, page 34, chunk 2507.07955_v2_p34_c5**
   - Score: `9.319563481755843`
   - Paper match: Expected paper/version
   - Passage: resembles the idea of increasing a vocabulary in tokenized models ( which would generally increase the average length of tokens ). superbpe ( liu et al. 2025 ) shows that allowing vocabulary tokens to cross whitespace boundaries can also improve performance. this is related to h - net ’ s motivation of higher - level chunking of words into phrases ; empirically, figure 4 shows how the 2 - stage h - net finds semantic multi - word groups in the inner stage. cross - tokenizer transfer. minixhofer, ponti, and vulic ( 2024 ) and minixhofer, vulic, and ponti ( 2025 ) address the problem of tokenizer transfer, or adapting models across different to...

5. **2507.07955 v2, page 16, chunk 2507.07955_v2_p16_c1**
   - Score: `9.029940267937933`
   - Paper match: Expected paper/version
   - Passage: 20b 30b 40b 50b 60b 70b 80b 90b 100b total training bytes 0. 74 0. 76 0. 78 0. 80 0. 82 0. 84 0. 86 0. 88 0. 90 validation bits - per - byte chinese ( f. - edu - chinese - v2. 1 ) 20b 30b 40b 50b 60b 70b 80b total training bytes 0. 36 0. 38 0. 40 0. 42 0. 44 code ( pile github ) h - net ( 2 - stage ) h - net ( space ) ( bpe ) transformer figure 5 : validation bits - per - byte ( bpb ) throughout training on chinese language and code modeling. h - net ( space ) and h - net ( 2 - stage ) are byte - level, while the transformers use the llama - 3 tokenizer which was designed for multilingual. h - net

#### Hybrid

1. **2507.07955 v2, page 20, chunk 2507.07955_v2_p20_c2**
   - Score: `0.02967032967032967`
   - Paper match: Expected paper/version
   - Passage: 0. 80 0. 85 0. 90 0. 95 1. 00 1. 05 bits - per - byte llamabyte ( 200m ) llamabyte moe ( 860m ) h - net ( 1 - stage, 680m ) h - net ( 2 - stage, 870m ) figure 12 : comparison to mixtures - of - experts. bits - per - byte comparison of h - net ( both 1 - stage and 2 - stage ) to llamabyte - moe, which is a flops - matched moe model that uses a similar number of parameters as h - net ( 2 - stage ). both h - nets perform much better than llamabyte - moe, implying that h - net ’ s capabilities do not just come from sparsity. these findings transfer to more general hierarchical structures ( such as a 2 - stage h - net at the byte level ), in which...

2. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c6**
   - Score: `0.01639344262295082`
   - Paper match: Expected paper/version
   - Passage: ##ursive design allows h - net to scale to arbitrary depths. in an - stage model, we denote components at each stage using superscripts : encoder networks as decoder networks as stages 0 <, with the main network m residing only at the final stage =. for example, a two - stage model contains e0, e1, m, d1, and d0, as illustrated 4chunking is a formal concept from cognitive psychology central to human memory and cognition, and is the inspiration for this work ’ s terminology. 5https : / / github. com / goombalab / hnet 6https : / / huggingface. co / cartesia - ai 4

3. **2410.00037 v1, page 65, chunk 2410.00037_v1_p65_c3**
   - Score: `0.01639344262295082`
   - Paper match: Other paper/version
   - Passage: can ’ t stand small talk and is forced to attend social gatherings. so moshi, what ’ s up? moshi : ( annoyed ) not much, just trying to avoid this endless stream of small talk here. user : oh, sorry man. i didn ’ t realize it was so boring for you. moshi : ( annoyed ) no, it ’ s not boring, it ’ s just mind - numbingly dull. i have cases to solve, not chat with strangers about their vacations. user : yeah, i can see why that would be frustrating. maybe next time i should just bring you some coffee and leave you alone. moshi : ( annoyed ) you think that would work? user : well, it ’ s worth a shot. moshi : ( annoyed ) oh, i ’ m sure it will be...

4. **2507.07955 v2, page 39, chunk 2507.07955_v2_p39_c7**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: the resulting h - net is able to recognize some, but not all, subword boundaries. results. the results from our distillation procedure are shown in table 8. h - net is able to approximately match performance across almost all benchmarks ; in general, h - net is not able to replicate the behavior of the tokenized model exactly, so it is not unexpected that the benchmarks are slightly worse. byte - latent transformer ( pagnoni et al. 2024, table 5 ) performs a similar experiment, and they see a greater gap among most benchmarks ( particularly piqa, arc - easy, and arc - challenge ) despite using a much larger amount of data ( 220b tokens versus...

5. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c3**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: global attention variant that is data - matched but uses 2× the flops. • h - net ( pool ) is much worse than all other h - net variants, validating that fixed - width chunking is not effective. • spacebyte is much worse than spacebyte + +, validating our strategy for network design as well as usage of mamba in the outer networks ( section 2. 1 ). spacebyte + + is in turn worse than h - net ( space ), validating our improved signal propagation techniques ( section 2. 3 ). • h - net ( space ) is a very strong model reaching the performance of the bpe transformer, validating the effect of data - dependent chunking strategies together with a well...

---

### HNET_02

**Question:** How does dynamic chunking determine chunk boundaries?

**Expected source:** 2507.07955 (version 2)

**Support criteria:** Explains how H-Net identifies boundaries or segments in a sequence dynamically.

#### Semantic

1. **2507.07955 v2, page 3, chunk 2507.07955_v2_p3_c3**
   - Score: `0.7406097650527954`
   - Paper match: Expected paper/version
   - Passage: empirically, the dynamic chunking module naturally compresses data to a similar resolution as bpe tokenizers ( 4. 5 - 5 bytes / chunk ) and qualitatively learns meaningful boundaries, all without any external supervision or heuristics. 3

2. **2507.07955 v2, page 33, chunk 2507.07955_v2_p33_c2**
   - Score: `0.5364454984664917`
   - Paper match: Expected paper/version
   - Passage: networks, and be able to create boundaries that are content - and context - aware. the only prior work we are aware of that attempted a true dynamic chunking method is ( one variant of ) the dynamic pooling transformer ( dpt ) ( nawrot, chorowski, et al. 2023 ), which incorporates stochastic exploration mechanisms using gumbel noise ( jang, gu, and poole 2017 ; maddison, mnih, and teh 2017 ) to enable differentiable boundary selection during training. despite their theoretical flexibility, trainable methods encounter critical challenges. the stochastic exploration process requires careful tuning of noise magnitudes and introduces high - varia...

3. **2507.07955 v2, page 32, chunk 2507.07955_v2_p32_c3**
   - Score: `0.5318076610565186`
   - Paper match: Expected paper/version
   - Passage: more appropriate inductive bias in contrast to language. sashimi specifically operated over 8 - bit quantized audio inputs, hence also was a form of byte - level modeling that used bpb as a metric. a. 1. 3 external chunking an improvement to hierarchical architectures with static downsampling is to use content - aware chunking strategies that attempt to identify natural token boundaries based on semantic or statistical properties of the input data. several recent models propose using the boundaries provided by an external module, with two main variations appearing. delimiter - based methods. the most intuitive content - aware approach segment...

4. **2507.07955 v2, page 33, chunk 2507.07955_v2_p33_c1**
   - Score: `0.5313564538955688`
   - Paper match: Expected paper/version
   - Passage: tuning entropy heuristics ( iii ) using hash embeddings, which can be considered an orthogonal architectural component which may be incorporated into h - net as well if desired. instead, we compared against spacebyte ( and our own stronger versions of spacebyte ), which we believe to be representative of the external - chunking family of methods and competitive to the entropy - based chunking strategy of blt ( for our main experiments such as english data ). a. 1. 4 dynamic chunking the ideal tokenizer - free architecture would incorporate a dynamic chunking method that attempts to learn optimal segmentation strategies directly from data thro...

5. **2507.07955 v2, page 14, chunk 2507.07955_v2_p14_c6**
   - Score: `0.5254122018814087`
   - Paper match: Expected paper/version
   - Passage: ( 1 - stage ) predominantly places boundaries at whitespace characters, closely mirroring the delimiters used by spacebyte. this indicates that h - net learns that word boundaries represent natural semantic units in text. this convergence to spacelike boundaries, discovered purely through end - to - end training, conversely validates spacebyte ’ s strong empirical performance. • hierarchical chunking patterns : the first stage of h - net ( 2 - stage ) combines spacelike boundaries with first few characters of each word. this strategy helps the model because once the initial positions of a word are identified, the remaining characters become h...

#### BM25

1. **2507.07955 v2, page 3, chunk 2507.07955_v2_p3_c3**
   - Score: `16.407514417120105`
   - Paper match: Expected paper/version
   - Passage: empirically, the dynamic chunking module naturally compresses data to a similar resolution as bpe tokenizers ( 4. 5 - 5 bytes / chunk ) and qualitatively learns meaningful boundaries, all without any external supervision or heuristics. 3

2. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c4**
   - Score: `16.076612880777933`
   - Paper match: Expected paper/version
   - Passage: discussion on tokenizer - free architectures in table 6. a. 1 autoregressive tokenizer - free architectures as outlined in section 1, prior work on autoregressive tokenizers for architectures can be divided into four categories : 1. non - hierarchical isotropic architectures. 2. hierarchical architectures with static chunking strategies, where chunk boundaries are content - agnostic ( usually some variant of fixed - width pooling ). 3. hierarchical architectures with external chunking strategeies, where chunk boundaries are provided by an external function or module. 4. hierarchical architectures with dynamic chunking strategies, where chunk ...

3. **2507.07955 v2, page 3, chunk 2507.07955_v2_p3_c1**
   - Score: `15.102919518970507`
   - Paper match: Expected paper/version
   - Passage: ( c ) smoothing module n d o f t o k e s t h e _ _ chunking! h e _ e n d _ o f _ t o k e n s! dechunking.. '! '! " # '! " $ '! " % 1 − '! 1 − '! " # 1 − '! " $ ( d ) upsampler ( b ) downsampler ( a ) routing module / 0 - / 0 " 0 " # $ *. + " dynamic chunking n _ e figure 1 : ( left ) architectural overview of h - net with a two - stage hierarchical design ( = 2 ). ( right ) dynamic chunking ( dc ). ( bottom - right ) key components of a chunking layer : ( a ) a routing module for dynamically drawing chunk boundaries, and ( b ) a downsampler that selectively retains vectors based on boundary indicators,

4. **2507.07955 v2, page 3, chunk 2507.07955_v2_p3_c2**
   - Score: `14.133061864820432`
   - Paper match: Expected paper/version
   - Passage: : ( a ) a routing module for dynamically drawing chunk boundaries, and ( b ) a downsampler that selectively retains vectors based on boundary indicators, reducing sequence length while preserving semantically significant positions. ( top - right ) key components of a dechunking layer : ( c ) a smoothing module for converting discrete chunks into interpolated representations, and ( d ) an upsampler that restores compressed vectors to their original resolution based on boundary indicators. linear in equation ( 3 ) and ste in equation ( 9 ) are omitted in the illustration for brevity. language model : with a single stage of dynamic chunking, a b...

5. **2507.07955 v2, page 6, chunk 2507.07955_v2_p6_c2**
   - Score: `13.78361185403212`
   - Paper match: Expected paper/version
   - Passage: ( i. e., + 1 ), we append all vectors with a shared trainable vector of dimension + 1 ; to reduce dimensions ( i. e., + 1 ), we take the first from each vector. we note that h - net ’ s performance can likely be improved with more careful tuning of the layer allocation and hyperpa - rameters between sub - networks. 2. 2 dynamic chunking ( dc ) h - net learns chunking boundaries through end - to - end training, allowing it to identify semantically meaningful units adaptively. furthermore, this dynamic approach enables the model to allocate computational resources efficiently by compressing low - information regions while preserving high - info...

#### Hybrid

1. **2507.07955 v2, page 3, chunk 2507.07955_v2_p3_c3**
   - Score: `0.03278688524590164`
   - Paper match: Expected paper/version
   - Passage: empirically, the dynamic chunking module naturally compresses data to a similar resolution as bpe tokenizers ( 4. 5 - 5 bytes / chunk ) and qualitatively learns meaningful boundaries, all without any external supervision or heuristics. 3

2. **2507.07955 v2, page 33, chunk 2507.07955_v2_p33_c2**
   - Score: `0.0304147465437788`
   - Paper match: Expected paper/version
   - Passage: networks, and be able to create boundaries that are content - and context - aware. the only prior work we are aware of that attempted a true dynamic chunking method is ( one variant of ) the dynamic pooling transformer ( dpt ) ( nawrot, chorowski, et al. 2023 ), which incorporates stochastic exploration mechanisms using gumbel noise ( jang, gu, and poole 2017 ; maddison, mnih, and teh 2017 ) to enable differentiable boundary selection during training. despite their theoretical flexibility, trainable methods encounter critical challenges. the stochastic exploration process requires careful tuning of noise magnitudes and introduces high - varia...

3. **2507.07955 v2, page 33, chunk 2507.07955_v2_p33_c1**
   - Score: `0.030330882352941176`
   - Paper match: Expected paper/version
   - Passage: tuning entropy heuristics ( iii ) using hash embeddings, which can be considered an orthogonal architectural component which may be incorporated into h - net as well if desired. instead, we compared against spacebyte ( and our own stronger versions of spacebyte ), which we believe to be representative of the external - chunking family of methods and competitive to the entropy - based chunking strategy of blt ( for our main experiments such as english data ). a. 1. 4 dynamic chunking the ideal tokenizer - free architecture would incorporate a dynamic chunking method that attempts to learn optimal segmentation strategies directly from data thro...

4. **2507.07955 v2, page 32, chunk 2507.07955_v2_p32_c3**
   - Score: `0.02976190476190476`
   - Paper match: Expected paper/version
   - Passage: more appropriate inductive bias in contrast to language. sashimi specifically operated over 8 - bit quantized audio inputs, hence also was a form of byte - level modeling that used bpb as a metric. a. 1. 3 external chunking an improvement to hierarchical architectures with static downsampling is to use content - aware chunking strategies that attempt to identify natural token boundaries based on semantic or statistical properties of the input data. several recent models propose using the boundaries provided by an external module, with two main variations appearing. delimiter - based methods. the most intuitive content - aware approach segment...

5. **2507.07955 v2, page 14, chunk 2507.07955_v2_p14_c6**
   - Score: `0.027884615384615386`
   - Paper match: Expected paper/version
   - Passage: ( 1 - stage ) predominantly places boundaries at whitespace characters, closely mirroring the delimiters used by spacebyte. this indicates that h - net learns that word boundaries represent natural semantic units in text. this convergence to spacelike boundaries, discovered purely through end - to - end training, conversely validates spacebyte ’ s strong empirical performance. • hierarchical chunking patterns : the first stage of h - net ( 2 - stage ) combines spacelike boundaries with first few characters of each word. this strategy helps the model because once the initial positions of a word are identified, the remaining characters become h...

---

### HNET_03

**Question:** How does hierarchical processing reduce sequence length?

**Expected source:** 2507.07955 (version 2)

**Support criteria:** Explains how the hierarchical representation reduces the number of units processed at higher levels.

#### Semantic

1. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c6**
   - Score: `0.5680764317512512`
   - Paper match: Expected paper/version
   - Passage: of sequence length may alleviate their limitations in retrieval on long sequences. this may be considered a form of dynamic state allocation. this paper has not focused on such implications, which would be a possible direction for future research. long context. similarly, an effect of the global hierarchical structure may be improved long context abilities, which is a common motivation for hierarchical models ( koutnik et al. 2014 ; chang et al. 2017 ). much research on sequence models again focuses on long context at the layer level ( poli et al. 2023 ; gu and dao 2024 ; vaswani et al. 2017 ), and we hypothesize that h - nets may provide gen...

2. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c5**
   - Score: `0.557580292224884`
   - Paper match: Expected paper/version
   - Passage: ##deh 2025 ) compress arbitrarily long sequences into fixed - size hidden states, offering higher efficiency at the expense of precise retrieval of information ( e. g. struggling with recall ( jelassi et al. 2024 ) ). h - net, however, is a global architectural design that is simultaneously orthogonal to, but may have interactive effects with, the choice of individual layers. for example, using deeper hierarchies with exclusively recurrent layers would preserve linear computation ( in sequence length ) but logarithmic state size, resembling newer sequence model layers such as log - linear attention ( guo et al. 2025 ) and prefix scannable mod...

3. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c3**
   - Score: `0.5372686386108398`
   - Paper match: Expected paper/version
   - Passage: ##cky batches of sequences that are too long and overflow the device memory. relatedly, one difficulty with stepping h - net in batched mode is that different tokens in the batch may require different amounts of compute. we believe that such considerations are not fundamental and will be an important subject of future work ; just as how related dynamic sparsity and conditional compute methods such as mixture - of - experts and speculative decoding ( leviathan, kalman, and matias 2023 ; chen et al. 2023 ) benefited from years of dedicated engineering improvements. deeper hierarchies. h - net is the first dynamic hierarchical model that can rec...

4. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c5**
   - Score: `0.5219252109527588`
   - Paper match: Expected paper/version
   - Passage: approach to modeling language with tokenizers is to simply model raw byte sequences with a standard sequence model architecture. since this naive approach suffers from computational challenges on long sequences, mam - babyte ( wang et al. 2024 ) proposed using a state space model for its linear - time efficiency. we similarly use mamba ( - 2 ) ( dao and gu 2024 ) layers in the outer stages of an h - net. notably, through extensive ablations we show that mamba is not just more efficient but also better at modeling high - resolution data such as text characters and dna base pairs. a. 1. 2 static chunking to reduce sequence length, several appro...

5. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c1**
   - Score: `0.5176851749420166`
   - Paper match: Expected paper/version
   - Passage: hierarchical chunking : from data to abstractions beyond addressing tokenization, h - net improves general sequence modeling across a wide range of settings. subword tokenization in language models is a special case of chunking — the process of building higher - level abstractions from low - level data — and is a central component of intelligence. 4 crucially, because h - net is fully end - to - end, it can be iterated recursively : the main network can itself be an h - net. intuitively, more stages of chunking represent higher order meanings ; just as characters can be combined into words, words can be combined into clauses, sentences, and b...

#### BM25

1. **2410.00037 v1, page 12, chunk 2410.00037_v1_p12_c3**
   - Score: `9.625006584136287`
   - Paper match: Other paper/version
   - Passage: and table 3 shows that this solution provides a better semantic - acoustic trade - off overall. 3. 4 generative audio modeling we now describe how we extend the base helium model to support the modeling of the audio tokens provided by the mimi codec. with our goal of achieving realistic spoken dialogue interactions, we further show how to model not just a single stream of audio, but two at the same time, one representing the user, and one the system. finally, we detail a novel feature, the inner monologue, which consists in a joint modeling of the textual and audio modalities on the system side, to improve the quality of interactions. 3. 4. 1...

2. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c4**
   - Score: `9.595368141181671`
   - Paper match: Expected paper/version
   - Passage: isotropic models ). we publicly release model code5 and pretrained checkpoints6. 2 h - net architecture h - nets are defined as hierarchical u - net - like networks, but with data - dependent dynamic subsampling that is learned end - to - end together with the rest of the model. we first introduce h - net ’ s hierarchical architecture for multi - level processing, establishing key design principles ( section 2. 1 ). we then present our dynamic chunking mechanism that learns content - aware compression through standard optimization ( section 2. 2 ). next, we detail architectural and optimization enhancements specifically tailored for hierarchi...

3. **2410.00037 v1, page 5, chunk 2410.00037_v1_p5_c4**
   - Score: `8.769345247409792`
   - Paper match: Other paper/version
   - Passage: manner. unlike spirit - lm, this allows representing all utterances both as text and speech, rather than switching between modalities ; in addition, the integration of acoustic tokens into the same generative model enables generating arbitrary voices and conditions, rather than a single speaker. besides, this hierarchical modeling described in section 3. 4. 4 allows decomposing the generation task without increasing the sequence length of the transformer ( vaswani et al., 2017 ) outputs, unlike chain - of - modality. moreover, inner monologue decomposes speech on a per - frame basis, which means that each prediction step outputs a speech fram...

4. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c5**
   - Score: `8.490595840492304`
   - Paper match: Expected paper/version
   - Passage: approach to modeling language with tokenizers is to simply model raw byte sequences with a standard sequence model architecture. since this naive approach suffers from computational challenges on long sequences, mam - babyte ( wang et al. 2024 ) proposed using a state space model for its linear - time efficiency. we similarly use mamba ( - 2 ) ( dao and gu 2024 ) layers in the outer stages of an h - net. notably, through extensive ablations we show that mamba is not just more efficient but also better at modeling high - resolution data such as text characters and dna base pairs. a. 1. 2 static chunking to reduce sequence length, several appro...

5. **2410.00037 v1, page 35, chunk 2410.00037_v1_p35_c4**
   - Score: `8.463868829177642`
   - Paper match: Other paper/version
   - Passage: ##shi, each addressed in a dedicated subsection : 1. how does our model behave in terms of producing toxic content? 2. how to avoid that the model regurgitates audio content from the training set? 3. how do we ensure that the model uses the voice we intend to give to moshi? 4. how to identify if a given content has been generated by moshi? 35

#### Hybrid

1. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c5**
   - Score: `0.03125`
   - Paper match: Expected paper/version
   - Passage: approach to modeling language with tokenizers is to simply model raw byte sequences with a standard sequence model architecture. since this naive approach suffers from computational challenges on long sequences, mam - babyte ( wang et al. 2024 ) proposed using a state space model for its linear - time efficiency. we similarly use mamba ( - 2 ) ( dao and gu 2024 ) layers in the outer stages of an h - net. notably, through extensive ablations we show that mamba is not just more efficient but also better at modeling high - resolution data such as text characters and dna base pairs. a. 1. 2 static chunking to reduce sequence length, several appro...

2. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c6**
   - Score: `0.030886196246139225`
   - Paper match: Expected paper/version
   - Passage: of sequence length may alleviate their limitations in retrieval on long sequences. this may be considered a form of dynamic state allocation. this paper has not focused on such implications, which would be a possible direction for future research. long context. similarly, an effect of the global hierarchical structure may be improved long context abilities, which is a common motivation for hierarchical models ( koutnik et al. 2014 ; chang et al. 2017 ). much research on sequence models again focuses on long context at the layer level ( poli et al. 2023 ; gu and dao 2024 ; vaswani et al. 2017 ), and we hypothesize that h - nets may provide gen...

3. **2410.00037 v1, page 12, chunk 2410.00037_v1_p12_c3**
   - Score: `0.01639344262295082`
   - Paper match: Other paper/version
   - Passage: and table 3 shows that this solution provides a better semantic - acoustic trade - off overall. 3. 4 generative audio modeling we now describe how we extend the base helium model to support the modeling of the audio tokens provided by the mimi codec. with our goal of achieving realistic spoken dialogue interactions, we further show how to model not just a single stream of audio, but two at the same time, one representing the user, and one the system. finally, we detail a novel feature, the inner monologue, which consists in a joint modeling of the textual and audio modalities on the system side, to improve the quality of interactions. 3. 4. 1...

4. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c5**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: ##deh 2025 ) compress arbitrarily long sequences into fixed - size hidden states, offering higher efficiency at the expense of precise retrieval of information ( e. g. struggling with recall ( jelassi et al. 2024 ) ). h - net, however, is a global architectural design that is simultaneously orthogonal to, but may have interactive effects with, the choice of individual layers. for example, using deeper hierarchies with exclusively recurrent layers would preserve linear computation ( in sequence length ) but logarithmic state size, resembling newer sequence model layers such as log - linear attention ( guo et al. 2025 ) and prefix scannable mod...

5. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c4**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: isotropic models ). we publicly release model code5 and pretrained checkpoints6. 2 h - net architecture h - nets are defined as hierarchical u - net - like networks, but with data - dependent dynamic subsampling that is learned end - to - end together with the rest of the model. we first introduce h - net ’ s hierarchical architecture for multi - level processing, establishing key design principles ( section 2. 1 ). we then present our dynamic chunking mechanism that learns content - aware compression through standard optimization ( section 2. 2 ). next, we detail architectural and optimization enhancements specifically tailored for hierarchi...

---

### HNET_04

**Question:** How does H-Net differ from static chunking approaches?

**Expected source:** 2507.07955 (version 2)

**Support criteria:** Compares learned or adaptive segmentation with fixed-size chunk boundaries.

#### Semantic

1. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c4**
   - Score: `0.6732239127159119`
   - Paper match: Expected paper/version
   - Passage: - net ( 1 - stage ) is stronger than h - net ( space ), validating that our dynamic chunking mechanism successfully learns how to segment data in a context - dependent way that improves over strong heuristics. • h - net ( 2 - stage ) is significantly better than h - net ( 1 - stage ), validating that iterated dynamic chunking can potentially learn a nested hierarchy of useful features, and leverage compute and parameters even more effectively. xl scale. at the xl scale, we zoom in more closely and compare only the strongest set of methods : spacebyte + +, h - net ( space ), h - net ( 1 - stage ), and h - net ( 2 - stage ). the same trends hol...

2. **2507.07955 v2, page 11, chunk 2507.07955_v2_p11_c4**
   - Score: `0.6577372550964355`
   - Paper match: Expected paper/version
   - Passage: t31 + m4 1024, 2048 h - net ( space ) spacelike 6. 0 1. 6b m4 + t31 + m4 1024, 2048 h - net ( 1 - stage ) byte 6 - dc 8192 4. 7 1. 3b m4 + t24 + m4 1024, 2048 h - net ( 2 - stage ) ( 3, 3 ) - dc 6. 9 1. 6b m4 + t1m4 + t27 + m4t1 + m4 1024, 1536, 2048 • h - net ( pool ) is a baseline ablating the effect of a simple chunking strategy that pools every, which is expected to be weaker than all of the data - dependent chunking strategies. • h - net ( 1 - stage ) is our full h - net method with dc learned end - to - end ( section 2. 2

3. **2507.07955 v2, page 5, chunk 2507.07955_v2_p5_c1**
   - Score: `0.6350181102752686`
   - Paper match: Expected paper/version
   - Passage: in figure 1 - ( left ). throughout this paper, we use superscripts to denote stage indices, though we omit them when all variables within an equation belong to the same stage. drawing inspiration from the u - net architecture ( ronneberger, fischer, and brox 2015 ), h - net progressively compresses input sequences into fewer vectors with richer semantic embeddings through a chunking layer, processes these representa - tions in the main network, then decompresses the sequence back to its original resolution using a dechunking layer. unlike traditional u - net designs, however, h - net dynamically determines chunking boundaries rather than usin...

4. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c3**
   - Score: `0.6323857307434082`
   - Paper match: Expected paper/version
   - Passage: global attention variant that is data - matched but uses 2× the flops. • h - net ( pool ) is much worse than all other h - net variants, validating that fixed - width chunking is not effective. • spacebyte is much worse than spacebyte + +, validating our strategy for network design as well as usage of mamba in the outer networks ( section 2. 1 ). spacebyte + + is in turn worse than h - net ( space ), validating our improved signal propagation techniques ( section 2. 3 ). • h - net ( space ) is a very strong model reaching the performance of the bpe transformer, validating the effect of data - dependent chunking strategies together with a well...

5. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c3**
   - Score: `0.6225306391716003`
   - Paper match: Expected paper/version
   - Passage: ##cky batches of sequences that are too long and overflow the device memory. relatedly, one difficulty with stepping h - net in batched mode is that different tokens in the batch may require different amounts of compute. we believe that such considerations are not fundamental and will be an important subject of future work ; just as how related dynamic sparsity and conditional compute methods such as mixture - of - experts and speculative decoding ( leviathan, kalman, and matias 2023 ; chen et al. 2023 ) benefited from years of dedicated engineering improvements. deeper hierarchies. h - net is the first dynamic hierarchical model that can rec...

#### BM25

1. **2507.07955 v2, page 32, chunk 2507.07955_v2_p32_c1**
   - Score: `13.543591719320743`
   - Paper match: Expected paper/version
   - Passage: hourglass transformer ( nawrot, tworkowski, et al. 2022 ) and megabyte ( yu, simig, et al. 2023 ) exemplify this strategy. other recent variants include the block transformer ( ho et al. 2024 ) and multiscale byte language model ( mblm ) ( egli, manica, and born 2025 ), which use similar multi - stage static chunking architectures. concurrently to h - net, the mblm also proposes using mamba layers in the outer stages. these approaches share conceptual similarity with spatial pooling operations in vision models that reduce resolution through fixed - window aggregation ( krizhevsky, sutskever, and hinton 2012 ; he et al. 2016 ). while these con...

2. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c5**
   - Score: `12.261483603416725`
   - Paper match: Expected paper/version
   - Passage: approach to modeling language with tokenizers is to simply model raw byte sequences with a standard sequence model architecture. since this naive approach suffers from computational challenges on long sequences, mam - babyte ( wang et al. 2024 ) proposed using a state space model for its linear - time efficiency. we similarly use mamba ( - 2 ) ( dao and gu 2024 ) layers in the outer stages of an h - net. notably, through extensive ablations we show that mamba is not just more efficient but also better at modeling high - resolution data such as text characters and dna base pairs. a. 1. 2 static chunking to reduce sequence length, several appro...

3. **2507.07955 v2, page 14, chunk 2507.07955_v2_p14_c6**
   - Score: `12.056127745303668`
   - Paper match: Expected paper/version
   - Passage: ( 1 - stage ) predominantly places boundaries at whitespace characters, closely mirroring the delimiters used by spacebyte. this indicates that h - net learns that word boundaries represent natural semantic units in text. this convergence to spacelike boundaries, discovered purely through end - to - end training, conversely validates spacebyte ’ s strong empirical performance. • hierarchical chunking patterns : the first stage of h - net ( 2 - stage ) combines spacelike boundaries with first few characters of each word. this strategy helps the model because once the initial positions of a word are identified, the remaining characters become h...

4. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c3**
   - Score: `11.26542653199325`
   - Paper match: Expected paper/version
   - Passage: global attention variant that is data - matched but uses 2× the flops. • h - net ( pool ) is much worse than all other h - net variants, validating that fixed - width chunking is not effective. • spacebyte is much worse than spacebyte + +, validating our strategy for network design as well as usage of mamba in the outer networks ( section 2. 1 ). spacebyte + + is in turn worse than h - net ( space ), validating our improved signal propagation techniques ( section 2. 3 ). • h - net ( space ) is a very strong model reaching the performance of the bpe transformer, validating the effect of data - dependent chunking strategies together with a well...

5. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c2**
   - Score: `11.042174890149202`
   - Paper match: Expected paper/version
   - Passage: representations. despite achieving strong empirical performance, it is widely known that traditional tokenization approaches in language models suffer from fundamental limitations that constrain model capabilities. fixed vocabularies exhibit biases toward high - resource languages, demonstrate fragility when handling adversarial inputs, and show lower performance on character - level tasks ( petrov et al. 2023 ; ahia, kumar, gonen, kasai, et al. 2023 ; belinkov and bisk 2017 ; sun et al. 2020 ; xue et al. 2022 ). these limitations stem from the static nature of predefined vocabularies, which cannot adapt their chunking strategies to input con...

#### Hybrid

1. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c4**
   - Score: `0.031544957774465976`
   - Paper match: Expected paper/version
   - Passage: - net ( 1 - stage ) is stronger than h - net ( space ), validating that our dynamic chunking mechanism successfully learns how to segment data in a context - dependent way that improves over strong heuristics. • h - net ( 2 - stage ) is significantly better than h - net ( 1 - stage ), validating that iterated dynamic chunking can potentially learn a nested hierarchy of useful features, and leverage compute and parameters even more effectively. xl scale. at the xl scale, we zoom in more closely and compare only the strongest set of methods : spacebyte + +, h - net ( space ), h - net ( 1 - stage ), and h - net ( 2 - stage ). the same trends hol...

2. **2507.07955 v2, page 12, chunk 2507.07955_v2_p12_c3**
   - Score: `0.03125`
   - Paper match: Expected paper/version
   - Passage: global attention variant that is data - matched but uses 2× the flops. • h - net ( pool ) is much worse than all other h - net variants, validating that fixed - width chunking is not effective. • spacebyte is much worse than spacebyte + +, validating our strategy for network design as well as usage of mamba in the outer networks ( section 2. 1 ). spacebyte + + is in turn worse than h - net ( space ), validating our improved signal propagation techniques ( section 2. 3 ). • h - net ( space ) is a very strong model reaching the performance of the bpe transformer, validating the effect of data - dependent chunking strategies together with a well...

3. **2507.07955 v2, page 22, chunk 2507.07955_v2_p22_c3**
   - Score: `0.029877369007803793`
   - Paper match: Expected paper/version
   - Passage: ##cky batches of sequences that are too long and overflow the device memory. relatedly, one difficulty with stepping h - net in batched mode is that different tokens in the batch may require different amounts of compute. we believe that such considerations are not fundamental and will be an important subject of future work ; just as how related dynamic sparsity and conditional compute methods such as mixture - of - experts and speculative decoding ( leviathan, kalman, and matias 2023 ; chen et al. 2023 ) benefited from years of dedicated engineering improvements. deeper hierarchies. h - net is the first dynamic hierarchical model that can rec...

4. **2507.07955 v2, page 11, chunk 2507.07955_v2_p11_c4**
   - Score: `0.02928692699490662`
   - Paper match: Expected paper/version
   - Passage: t31 + m4 1024, 2048 h - net ( space ) spacelike 6. 0 1. 6b m4 + t31 + m4 1024, 2048 h - net ( 1 - stage ) byte 6 - dc 8192 4. 7 1. 3b m4 + t24 + m4 1024, 2048 h - net ( 2 - stage ) ( 3, 3 ) - dc 6. 9 1. 6b m4 + t1m4 + t27 + m4t1 + m4 1024, 1536, 2048 • h - net ( pool ) is a baseline ablating the effect of a simple chunking strategy that pools every, which is expected to be weaker than all of the data - dependent chunking strategies. • h - net ( 1 - stage ) is our full h - net method with dc learned end - to - end ( section 2. 2

5. **2507.07955 v2, page 5, chunk 2507.07955_v2_p5_c1**
   - Score: `0.029206349206349208`
   - Paper match: Expected paper/version
   - Passage: in figure 1 - ( left ). throughout this paper, we use superscripts to denote stage indices, though we omit them when all variables within an equation belong to the same stage. drawing inspiration from the u - net architecture ( ronneberger, fischer, and brox 2015 ), h - net progressively compresses input sequences into fewer vectors with richer semantic embeddings through a chunking layer, processes these representa - tions in the main network, then decompresses the sequence back to its original resolution using a dechunking layer. unlike traditional u - net designs, however, h - net dynamically determines chunking boundaries rather than usin...

---

### HNET_05

**Question:** How does H-Net preserve autoregressive properties?

**Expected source:** 2507.07955 (version 2)

**Support criteria:** Explains the paper's treatment of autoregressive sequence modelling and causal generation.

#### Semantic

1. **2507.07955 v2, page 10, chunk 2507.07955_v2_p10_c6**
   - Score: `0.5355260372161865`
   - Paper match: Expected paper/version
   - Passage: section 2. 3 ), in particular, adding post - network norms, residual projections, and learning rate multipliers on the outer networks. h - net ( space ) differs from our full h - net only through the chunking function. 10here, we use token in the autoregressive generation sense, referring to one time step, not in the literal bpe token sense. 11this was called the " transformer + + " in gu and dao ( 2024 ) ; since by now it is firmly established, we remove the " + + ". 12blt is another architecture with external supervision using entropy instead of delimiters, but is unfortunately too complex to set up and control as a baseline. we believe tha...

2. **2507.07955 v2, page 9, chunk 2507.07955_v2_p9_c5**
   - Score: `0.5074223279953003`
   - Paper match: Expected paper/version
   - Passage: outer stages seem to accelerate learning the chunking mechanism. 2. 4 autoregressive training and inference every component of h - net ( i. e., encoder -, decoder -, main - networks, and the dynamic chunking mechanism ) is carefully designed to preserve autoregressive properties essential for language modeling. training. during training, h - net employs standard causal masking across all sequence mixing layers. dc maintains causality by computing boundary probabilities based only on current and previous representations. specifically, the boundary probability the current and previous positions ( equation ( 4 ) ), ensuring no information leakag...

3. **2507.07955 v2, page 9, chunk 2507.07955_v2_p9_c6**
   - Score: `0.49018555879592896`
   - Paper match: Expected paper/version
   - Passage: only on past compressed representations. inference. for inference, h - net generates raw bytes ( or whatever the outermost modality is ) autoregressively with a modified procedure to handle its hierarchical structure. generation with a prompt proceeds as follows : 9we later realized that spacebyte also followed mup lr scaling ( yang and hu 2020 ) to account for model dimension ( slagle 2024, appendix b. 2 ) ( but did not account for batch size scaling, as we do ). our reimplementation did not do this and therefore is not fully faithful to the original spacebyte. 9

4. **2507.07955 v2, page 36, chunk 2507.07955_v2_p36_c4**
   - Score: `0.4323854446411133`
   - Paper match: Expected paper/version
   - Passage: default compression in h - net performs on - par with the other variants as demonstrated in figure 13 - right. this shows that the sequence mixing layers in encoder are trained to implicitly compress necessary context into vectors at boundaries, without explicit compression mechanisms such as pooling or cross - attention. 36

5. **2507.07955 v2, page 33, chunk 2507.07955_v2_p33_c3**
   - Score: `0.431045800447464`
   - Paper match: Expected paper/version
   - Passage: - to - end ( stochastic reparameterization ) variant of dpt underperformed the external chunking variants ( drawing boundaries on entropy spikes or whitespaces ) ( nawrot, chorowski, et al. 2023 ), illustrating the difficulty of this problem. furthermore, the training instability prevented dpt from expanding to multiple hierarchical stages, constraining these methods to single - stage chunking. we additionally highlight simple architectural modifications of dpt motivated by improved inference ( fleshman and van durme 2023 ) or multilingual ability ( ahia, kumar, gonen, hofmann, et al. 2024 ). such techniques can also be easily adapted to h - ...

#### BM25

1. **2507.07955 v2, page 9, chunk 2507.07955_v2_p9_c5**
   - Score: `16.869217863786464`
   - Paper match: Expected paper/version
   - Passage: outer stages seem to accelerate learning the chunking mechanism. 2. 4 autoregressive training and inference every component of h - net ( i. e., encoder -, decoder -, main - networks, and the dynamic chunking mechanism ) is carefully designed to preserve autoregressive properties essential for language modeling. training. during training, h - net employs standard causal masking across all sequence mixing layers. dc maintains causality by computing boundary probabilities based only on current and previous representations. specifically, the boundary probability the current and previous positions ( equation ( 4 ) ), ensuring no information leakag...

2. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c4**
   - Score: `14.204444428618395`
   - Paper match: Expected paper/version
   - Passage: isotropic models ). we publicly release model code5 and pretrained checkpoints6. 2 h - net architecture h - nets are defined as hierarchical u - net - like networks, but with data - dependent dynamic subsampling that is learned end - to - end together with the rest of the model. we first introduce h - net ’ s hierarchical architecture for multi - level processing, establishing key design principles ( section 2. 1 ). we then present our dynamic chunking mechanism that learns content - aware compression through standard optimization ( section 2. 2 ). next, we detail architectural and optimization enhancements specifically tailored for hierarchi...

3. **2410.00037 v1, page 35, chunk 2410.00037_v1_p35_c3**
   - Score: `9.85055054173471`
   - Paper match: Other paper/version
   - Passage: ##ance suffers significant drops when quantizing the model weights below 6 bits using post - training only quantization. following recent quantization techniques ( tseng et al., 2024 ), we may expect improved performance at lower bitwidth by using quantized aware finetuning instead of ptq. however, as moshi ’ s training pipeline from section 4 involves multiple stage and training datasets, this would require a more thorough investigation into designing quantized training phases and calibration datasets, to preserve all of moshi ’ s abilities lost after quantization. 6 safety in parallel with the development of moshi, we explore different dire...

4. **2507.07955 v2, page 20, chunk 2507.07955_v2_p20_c5**
   - Score: `9.679362757433697`
   - Paper match: Expected paper/version
   - Passage: ##zeer 2022 ) and similar parameter count as ours ( figure 12 ). while sparsity does improve llamabyte performance, it is still far worse than either flops - matched h - net ( 1 - stage ) or h - net ( 2 - stage ), even with similar parameter count. we interpret this result as : h - net not only achieves sparsity, but does so in a more semantically meaningful manner, which allows for better scaling than even generic sparse methods. 20

5. **2507.07955 v2, page 31, chunk 2507.07955_v2_p31_c3**
   - Score: `8.974246498346318`
   - Paper match: Expected paper/version
   - Passage: reliance on predefined vocabularies. • in appendix a. 1, we discuss the most directly related prior work on autoregressive sequence models, extending the overview from section 1. • in appendix a. 2, we discuss non - autoregressive models. we note that essentially all autoregressive architectures can be turned into non - autoregressive architectures ( including our proposed h - net ), and vice versa, which provide possible extensions of h - net in future work. however, we provide this delineation because it marks an important difference in motivation that influences design considerations and downstream evaluations. • appendix a. 3 mentions oth...

#### Hybrid

1. **2507.07955 v2, page 9, chunk 2507.07955_v2_p9_c5**
   - Score: `0.03252247488101534`
   - Paper match: Expected paper/version
   - Passage: outer stages seem to accelerate learning the chunking mechanism. 2. 4 autoregressive training and inference every component of h - net ( i. e., encoder -, decoder -, main - networks, and the dynamic chunking mechanism ) is carefully designed to preserve autoregressive properties essential for language modeling. training. during training, h - net employs standard causal masking across all sequence mixing layers. dc maintains causality by computing boundary probabilities based only on current and previous representations. specifically, the boundary probability the current and previous positions ( equation ( 4 ) ), ensuring no information leakag...

2. **2507.07955 v2, page 10, chunk 2507.07955_v2_p10_c6**
   - Score: `0.029051670471052088`
   - Paper match: Expected paper/version
   - Passage: section 2. 3 ), in particular, adding post - network norms, residual projections, and learning rate multipliers on the outer networks. h - net ( space ) differs from our full h - net only through the chunking function. 10here, we use token in the autoregressive generation sense, referring to one time step, not in the literal bpe token sense. 11this was called the " transformer + + " in gu and dao ( 2024 ) ; since by now it is firmly established, we remove the " + + ". 12blt is another architecture with external supervision using entropy instead of delimiters, but is unfortunately too complex to set up and control as a baseline. we believe tha...

3. **2507.07955 v2, page 4, chunk 2507.07955_v2_p4_c4**
   - Score: `0.016129032258064516`
   - Paper match: Expected paper/version
   - Passage: isotropic models ). we publicly release model code5 and pretrained checkpoints6. 2 h - net architecture h - nets are defined as hierarchical u - net - like networks, but with data - dependent dynamic subsampling that is learned end - to - end together with the rest of the model. we first introduce h - net ’ s hierarchical architecture for multi - level processing, establishing key design principles ( section 2. 1 ). we then present our dynamic chunking mechanism that learns content - aware compression through standard optimization ( section 2. 2 ). next, we detail architectural and optimization enhancements specifically tailored for hierarchi...

4. **2507.07955 v2, page 9, chunk 2507.07955_v2_p9_c6**
   - Score: `0.015873015873015872`
   - Paper match: Expected paper/version
   - Passage: only on past compressed representations. inference. for inference, h - net generates raw bytes ( or whatever the outermost modality is ) autoregressively with a modified procedure to handle its hierarchical structure. generation with a prompt proceeds as follows : 9we later realized that spacebyte also followed mup lr scaling ( yang and hu 2020 ) to account for model dimension ( slagle 2024, appendix b. 2 ) ( but did not account for batch size scaling, as we do ). our reimplementation did not do this and therefore is not fully faithful to the original spacebyte. 9

5. **2410.00037 v1, page 35, chunk 2410.00037_v1_p35_c3**
   - Score: `0.015873015873015872`
   - Paper match: Other paper/version
   - Passage: ##ance suffers significant drops when quantizing the model weights below 6 bits using post - training only quantization. following recent quantization techniques ( tseng et al., 2024 ), we may expect improved performance at lower bitwidth by using quantized aware finetuning instead of ptq. however, as moshi ’ s training pipeline from section 4 involves multiple stage and training datasets, this would require a more thorough investigation into designing quantized training phases and calibration datasets, to preserve all of moshi ’ s abilities lost after quantization. 6 safety in parallel with the development of moshi, we explore different dire...

---

## 3. Per-paper comparison

Hit@1 and Hit@5 are calculated separately for each expected paper.

| Expected paper | Method | Questions | Hit@1 | Hit@5 |
|---|---|---:|---:|---:|
| 1706.03762 | Semantic | 5 | 80.00% | 100.00% |
| 1706.03762 | BM25 | 5 | 80.00% | 100.00% |
| 1706.03762 | Hybrid | 5 | 100.00% | 100.00% |
| 2410.00037 | Semantic | 5 | 100.00% | 100.00% |
| 2410.00037 | BM25 | 5 | 100.00% | 100.00% |
| 2410.00037 | Hybrid | 5 | 100.00% | 100.00% |
| 2507.07955 | Semantic | 5 | 100.00% | 100.00% |
| 2507.07955 | BM25 | 5 | 60.00% | 100.00% |
| 2507.07955 | Hybrid | 5 | 100.00% | 100.00% |

## 4. Evaluation configuration

- Semantic top_k: 5
- BM25 top_k: 5
- Hybrid top_k: 5
- Hybrid candidate_k: 20
- Semantic embedding model: all-MiniLM-L6-v2
- Hybrid fusion: Reciprocal Rank Fusion
- RRF constant: 60 (configured in HybridRetriever)
- Chunk size: 192 tokens
- Chunk overlap: 32 tokens

## 5. Evidence relevance review

The report records expected-paper matches, but does not automatically grade whether a passage directly supports the question. That assessment requires checking the retrieved passage against the support criteria and the original paper.
