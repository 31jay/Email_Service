import streamlit as st
import pandas as pd

def render_data_table(df):
    """Render the data table with filters and selection"""
    st.subheader("Recipients")
    
    # Add filters
    col1, col2 = st.columns(2)
    
    with col1:
        # Text filter
        search_term = st.text_input(
            "Search",
            placeholder="Search in all columns"
        )
    
    with col2:
        # Column filter
        if len(df.columns) > 0:
            filter_column = st.selectbox(
                "Filter by column",
                options=["All"] + list(df.columns)
            )
        else:
            filter_column = "All"
    
    # Apply filters
    filtered_df = df.copy()
    
    if search_term:
        # Search across all columns
        mask = filtered_df.astype(str).apply(
            lambda x: x.str.contains(search_term, case=False, na=False)
        ).any(axis=1)
        filtered_df = filtered_df[mask]
    
    if filter_column != "All" and filter_column in df.columns:
        unique_values = df[filter_column].dropna().unique()
        if len(unique_values) > 0:
            filter_value = st.selectbox(
                f"Select {filter_column}",
                options=["All"] + list(unique_values)
            )
            if filter_value != "All":
                filtered_df = filtered_df[filtered_df[filter_column] == filter_value]
    
    # Display record count
    st.write(f"**Records:** {len(filtered_df)} of {len(df)}")
    
    # Selection options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        select_all = st.button("Select All", width='stretch')
    with col2:
        select_none = st.button("Select None", width='stretch')
    with col3:
        select_filtered = st.button("Select Filtered", width='stretch')
    
    # Initialize selection state
    if 'selected_indices' not in st.session_state:
        st.session_state.selected_indices = set()
    
    # Handle selection buttons
    if select_all:
        st.session_state.selected_indices = set(df.index)
    elif select_none:
        st.session_state.selected_indices = set()
    elif select_filtered:
        st.session_state.selected_indices = set(filtered_df.index)
    
    # Create checkbox column
    display_df = filtered_df.copy()
    display_df.insert(0, "Select", False)
    
    # Update checkbox states based on session state
    for idx in display_df.index:
        if idx in st.session_state.selected_indices:
            display_df.loc[idx, "Select"] = True
    
    # Display the dataframe with checkboxes
    edited_df = st.data_editor(
        display_df,
        hide_index=True,
    width='stretch',
        column_config={
            "Select": st.column_config.CheckboxColumn(
                "Select",
                help="Select recipients for email",
                default=False,
                width="small"
            )
        },
        disabled=[col for col in display_df.columns if col != "Select"]
    )
    
    # Update selection state based on edited dataframe
    selected_in_view = edited_df[edited_df["Select"] == True].index.tolist()
    unselected_in_view = edited_df[edited_df["Select"] == False].index.tolist()
    
    # Update session state
    for idx in selected_in_view:
        st.session_state.selected_indices.add(idx)
    for idx in unselected_in_view:
        st.session_state.selected_indices.discard(idx)
    
    # Get selected rows from original dataframe
    selected_rows = df.loc[list(st.session_state.selected_indices)]
    
    # Display selection summary
    if not selected_rows.empty:
        st.success(f"Selected {len(selected_rows)} recipients for email")
    else:
        st.info("No recipients selected")
    
    return selected_rows